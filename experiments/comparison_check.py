"""Independent integer replay for Dovetail/Comparisons.v. No search imports."""
import json
from pathlib import Path
import shutil
import subprocess
import tempfile


def _unique(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("duplicate JSON field")
    return dict(pairs)


def parse(text):
    return json.loads(text, object_pairs_hook=_unique)


def _integers(values, size):
    if (not isinstance(values, list) or len(values) != size
            or any(type(k) is not int for k in values)):
        raise ValueError(f"expected {size} integers")
    return values


def table(problem):
    """A caller supplies the rows independently of the proposed answer."""
    if not isinstance(problem, dict) or set(problem) != {"columns", "rows"}:
        raise ValueError("expected exactly columns and rows")
    cols, rows = problem["columns"], problem["rows"]
    if (not isinstance(cols, list) or not cols or cols[0] != "magnitude"
            or any(type(c) is not str or not c for c in cols)
            or len(set(cols)) != len(cols) or not isinstance(rows, list)):
        raise ValueError("use distinct column names starting with magnitude and a list of rows")
    for row in rows:
        _integers(row, len(cols))
    return len(cols), rows


def check(problem, proof):
    """Return a local conclusion only. All rows are weak inequalities <= 0."""
    n, rows = table(problem)
    if not isinstance(proof, dict):
        raise ValueError("expected an object containing weights or vector")
    if set(proof) == {"weights"}:
        w = _integers(proof["weights"], len(rows))
        if any(k < 0 for k in w):
            raise ValueError("negative multiplier")
        total = [sum(k*r[j] for k, r in zip(w, rows)) for j in range(n)]
        if total[0] <= 0 or any(total[1:]):
            raise ValueError("need a positive first coefficient and cancellation everywhere else")
        return {"result": "excluded", "sum": total}
    if set(proof) == {"vector"}:
        v = _integers(proof["vector"], n)
        dots = [sum(a*b for a, b in zip(row, v)) for row in rows]
        if v[0] <= 0 or any(x > 0 for x in dots):
            raise ValueError("vector fails a row or the strict magnitude test")
        return {"result": "survives", "slack": [-x for x in dots]}
    raise ValueError("expected exactly weights or vector")


def direction_table(problem):
    """Set magnitude to zero and ask for a strictly positive change of scale."""
    n, rows = table(problem)
    if n < 2 or problem["columns"][1] != "scale":
        raise ValueError("the second column must be scale")
    return {"columns": ["magnitude", *problem["columns"][2:]], "rows": [r[1:] for r in rows]}


def check_scale(problem, proof):
    """Keep the base comparisons. Could any added row d*magnitude <= scale close?"""
    directions = direction_table(problem)
    if not isinstance(proof, dict) or "base" not in proof:
        raise ValueError("expected a base certificate")
    base = check(problem, proof["base"])
    if base["result"] == "excluded":
        if set(proof) != {"base"}:
            raise ValueError("the base exclusion suffices")
        return base
    if set(proof) != {"base", "direction"}:
        raise ValueError("expected base and direction certificates")
    ray = proof["direction"]
    if check(directions, ray)["result"] == "survives":
        return {"result": "unbounded", "direction": [0, *ray["vector"]]}

    # Lift the nonnegative weights back to the original rows.
    w = ray["weights"]
    a = sum(k*r[0] for k, r in zip(w, problem["rows"]))
    b = sum(k*r[1] for k, r in zip(w, problem["rows"]))
    d = max(1, (-a)//b + 1)
    row = [d, -1]+[0]*(len(problem["columns"])-2)
    conditional = {**problem, "rows": [row, *problem["rows"]]}
    weights = [b, *w]
    total = check(conditional, {"weights": weights})["sum"]
    return {"result": "bounded", "bound": [a, b], "if_added": row,
            "conditional_weights": weights, "conditional_sum": total}


def literal(xs):
    return "[" + "; ".join(map(str, xs)) + "]"


def rocq_source(problem, proof):
    """Emit a closed theorem about the actual integer table. Only render integers."""
    check(problem, proof)
    m = literal(literal(row) for row in problem["rows"])
    if "weights" in proof:
        claim = "forall x, rival_vector packet x -> False"
        use = "exclusion_sound packet " + literal(proof["weights"])
    else:
        v = literal(proof["vector"])
        claim = f"rival_vector packet (map IZR {v})"
        use = "survivor_sound packet " + v
    return f"""From Stdlib Require Import List ZArith Reals.
From Dovetail Require Import Comparisons.
Import ListNotations.
Open Scope Z_scope.
Definition packet : list (list Z) := {m}.
Theorem replay : {claim}.
Proof. apply ({use}). vm_compute. reflexivity. Qed.
"""


def scale_source(problem, proof):
    """Replay the hypothetical refinement or prove survival at every precision."""
    verdict = check_scale(problem, proof)
    if verdict["result"] == "excluded":
        return rocq_source(problem, proof["base"])
    m = literal(literal(row) for row in problem["rows"])
    v = literal(proof["base"]["vector"])
    if verdict["result"] == "unbounded":
        y = literal(proof["direction"]["vector"])
        claim = "forall d, exists z, survivor (sharpen d packet) z = true"
        use = f"apply (scale_escape packet {v} {y}); vm_compute; reflexivity."
    else:
        d = verdict["if_added"][0]
        w = literal(verdict["conditional_weights"])
        ray = literal(proof["direction"]["weights"])
        claim = (f"survivor packet {v} = true /\\ "
                 f"exclusion (directions packet) {ray} = true /\\ "
                 f"exclusion (sharpen {d} packet) {w} = true")
        use = "vm_compute. repeat split."
    return f"""From Stdlib Require Import List ZArith.
From Dovetail Require Import Comparisons Scale.
Import ListNotations.
Open Scope Z_scope.
Definition packet : list (list Z) := {m}.
Theorem replay : {claim}.
Proof. {use} Qed.
"""


def kernel(problem, proof, scale=False):
    """Compile the generated closed client and check its dependencies."""
    source = (scale_source if scale else rocq_source)(problem, proof)
    library = Path(__file__).resolve().parents[1]/"Dovetail"
    modules = ["Comparisons"] + (["Elimination", "Scale"] if scale else [])
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root/"Dovetail").mkdir()
        for name in modules:
            shutil.copyfile(library/(name+".v"), root/"Dovetail"/(name+".v"))
        (root/"Replay.v").write_text(source)
        flags = ["-Q", "Dovetail", "Dovetail"]
        for file in [f"Dovetail/{name}.v" for name in modules]+["Replay.v"]:
            subprocess.run(["rocq", "compile", "-q", *flags, file], cwd=root, check=True)
        subprocess.run(["rocq", "check", "-silent", *flags, *("Dovetail."+n for n in modules), "Replay"],
                       cwd=root, check=True)
