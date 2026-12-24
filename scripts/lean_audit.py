"""Run with lake env. Build, replay and inspect the same set of Lean modules."""
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def name(path):
    if not all(re.fullmatch(r"[A-Za-z_][A-Za-z_0-9]*", part) for part in path.with_suffix("").parts):
        raise ValueError(f"unsupported Lean module path {path}")
    return ".".join(path.with_suffix("").parts)


def program(modules):
    imports = "".join(f"import {mod}\n" for mod in modules)
    names = ", ".join("`"+mod for mod in modules)
    return "import Lean\n"+imports+"""
open Lean in
set_option maxHeartbeats 0 in
run_cmd do
  let env ← getEnv
  let header := env.header
  let mut checked : Nat := 0
  let mut deps : NameSet := {}
  for mod in ["""+names+"""] do
    let some i := header.moduleNames.idxOf? mod | throwError "Missing module {mod}"
    for ci in header.moduleData[i]!.constants do
      if ci.isUnsafe || (Compiler.getImplementedBy? env ci.name).isSome then throwError "Unsafe declaration {ci.name}"
      for ax in ← collectAxioms ci.name do
        unless [`propext, `Classical.choice, `Quot.sound].contains ax do
          throwError "Unexpected axiom {ax} in {ci.name}"
        deps := deps.insert ax
      checked := checked + 1
    logInfo m!"Checked module {mod} ({header.moduleData[i]!.constants.size})"
  logInfo m!"Checked {checked} constants using {deps.toList}"
"""


def replay(modules, env):
    # leanchecker matches prefixes. Check that each actual module was replayed.
    roots = sorted({mod.split(".")[0] for mod in modules})
    run = subprocess.run(["leanchecker", "-v", *roots], env=env, check=True,
                         stdout=subprocess.PIPE, text=True)
    done = {line[len("replaying "):] for line in run.stdout.splitlines()
            if line.startswith("replaying ")}
    if not set(modules) <= done:
        raise ValueError(f"modules missing from kernel replay {set(modules) - done}")
    subprocess.run(["lean", "--stdin"], env=env, input=program(modules), text=True, check=True)


def main():
    os.chdir(ROOT)
    mods = [name(p) for p in sorted(Path("Dovetail").rglob("*.lean"))]
    mods += [name(p.relative_to("clients")) for p in sorted(Path("clients").rglob("*.lean"))]
    if len(set(mods)) != len(mods):
        raise ValueError("duplicate Lean module")
    subprocess.run(["lake", "build", *("+"+mod for mod in mods)], check=True)
    env = dict(os.environ, LEAN_NUM_THREADS="4")
    replay(mods, env)
    # Keep the standalone readers separate from the library namespace.
    with tempfile.TemporaryDirectory() as tmp:
        env["LEAN_PATH"] = tmp+os.pathsep+env["LEAN_PATH"]
        folder = Path(tmp)/"Reading"
        folder.mkdir()
        readers = []
        for source in sorted(Path("reports/sol-15/work").rglob("*.lean")):
            local = folder / source.relative_to("reports/sol-15/work")
            local.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, local)
            readers.append(name(local.relative_to(tmp)))
            subprocess.run(["lean", "-R", tmp, "-o", local.with_suffix(".olean"), local],
                           env=env, check=True)
        replay(readers, env)


if __name__ == "__main__":
    main()
