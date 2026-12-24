#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
python3 - <<'PY'
import pathlib, sys
print("Python", sys.version.split()[0], "reference", pathlib.Path(".python-version").read_text().strip())
if sys.version_info < (3, 9) or not __debug__:
    sys.exit("requires Python 3.9+ with assertions")
PY
./scripts/connections
./scripts/check-recovery
lake env python3 -B scripts/lean_audit.py
python3 -B experiments/near_bridge.py
audit=$(mktemp -d)
trap 'rm -f "$audit/small"; rmdir "$audit"' EXIT
python3 -m unittest discover -s experiments -v
for name in walk curves reader controls; do python3 "experiments/$name.py"; done
for name in small companions four five dated389; do
    record="notes/$name-run.txt"
    if [ "$name" = small ]; then record=notes/first-run.txt; fi
    if [ "$name" = dated389 ]; then record=notes/389-run.txt; fi
    python3 "experiments/$name.py" > "$audit/small"
    cat "$audit/small"
    diff -u "$record" "$audit/small"
done
./scripts/read --check
