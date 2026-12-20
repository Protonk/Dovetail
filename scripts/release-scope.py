"""Size a *local* sparse checkout of openai/math. No fetch, Lean or Lake."""
import re
import subprocess
import sys
from pathlib import Path

PIN = 'da599f2cecbc41da346df8a6f7af76ef37f27771'
checkout = Path(__file__).resolve().parents[1] / 'sources/local/oai/math'
if not checkout.is_dir():
    sys.exit("Optional reading copy absent. See teaching/reading.md.")


def git(*args):
    return subprocess.check_output(['git', '-C', str(checkout), *args], text=True)


if git('rev-parse', 'HEAD').strip() != PIN:
    sys.exit('Different revision. See teaching/reading.md.')
files = git('ls-tree', '-r', '--name-only', 'HEAD', 'lean').splitlines()
print('Lean files in release lean/', sum(f.endswith('.lean') for f in files))
base = checkout / 'lean'
print('Toolchain', (base / 'lean-toolchain').read_text().strip())

# This only follows simple import lines in files already present. It neither
# parses Lean nor estimates memory. Missing names are the frontier, not a total.
pattern = re.compile(r'^(?:(?:public|private|meta|all) +)*import +(OAI\.[\w.]+)', re.M)
for name in ('EllipticRank', 'BSD.WeakBSD', 'ShaFiniteness.Comparator', 'ShaAV.Comparator'):
    stack = ['OAI.NumberTheory.' + name]
    seen, missing = set(), set()
    while stack:
        m = stack.pop()
        if m in seen or m in missing:
            continue
        file = base.joinpath(*m.split('.')).with_suffix('.lean')
        if file.is_file():
            seen.add(m)
            stack.extend(pattern.findall(file.read_text()))
        else:
            missing.add(m)
    print(name, len(seen), 'local modules reached,', len(missing), 'missing imports at boundary')
