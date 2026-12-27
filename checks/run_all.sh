#!/bin/sh
# SPDX-License-Identifier: Apache-2.0
set -eu
cd "$(dirname "$0")"
exec "${PYTHON:-python3}" -I -B - <<'PY'
"""Run serially. A wrong exception or an unexpected pass fails the replay."""
from difflib import unified_diff
from pathlib import Path
import subprocess
import sys

suites = {
    "replay.py": ("wrong-order", "wrong-source", "no-phase", "omit-skip", "tie", "weak-hole"),
    "lemmas.py": ("closed", "one-mark", "wrong-root", "lose-log"),
    "words.py": ("false-uniform", "wrong-inverse", "one-letter"),
    "signrank.py": ("drop-cross", "drop-equal"),
}
observed = []
for program, controls in suites.items():
    for case in ("", *controls):
        args = [sys.executable, "-I", "-B", program]
        if case:
            args.append(case)
        p = subprocess.run(args, capture_output=True)
        if not case and p.returncode == 0 and not p.stderr:
            observed.append(p.stdout)
        elif case and p.returncode == 1 and p.stderr:
            reason = p.stderr.splitlines()[-1]
            if not reason.startswith(b"AssertionError: "):
                sys.stderr.buffer.write(p.stderr)
                sys.exit(f"Unexpected error in {program} {case}")
            observed.append(b"REJECT " + case.encode() + b" | " + reason + b"\n")
        else:
            sys.stderr.buffer.write(p.stdout + p.stderr)
            sys.exit(f"Unexpected result from {program} {case} (exit {p.returncode})")
actual = b"".join(observed)
expected = Path("expected.txt").read_bytes()
if actual != expected:
    sys.stderr.writelines(unified_diff(expected.decode().splitlines(True),
                                      actual.decode().splitlines(True),
                                      "expected.txt", "actual"))
    sys.exit("Check transcript differs")
sys.stdout.buffer.write(actual)
PY
