"""Run every solution and test file in the repo root and report PASS/FAIL.

Solutions are the date-prefixed files (YYYY-MM-DD-<slug>.py); tests are
test_*.py. Each file runs as its own process with the current Python, so a
file passes when it exits with code 0 (all its asserts held).

Usage:  python run_all.py
Exits with code 1 if any file fails.
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TIMEOUT_SECONDS = 60


def find_files() -> list[Path]:
    solutions = ROOT.glob("[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]-*.py")
    tests = ROOT.glob("test_*.py")
    return sorted(solutions) + sorted(tests)


def run(path: Path) -> tuple[bool, str]:
    try:
        result = subprocess.run(
            [sys.executable, path.name],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=TIMEOUT_SECONDS,
        )
    except subprocess.TimeoutExpired:
        return False, f"timed out after {TIMEOUT_SECONDS}s"
    output = (result.stdout + result.stderr).strip()
    return result.returncode == 0, output


def main() -> int:
    files = find_files()
    failed = []
    for path in files:
        ok, output = run(path)
        print(f"{'PASS' if ok else 'FAIL'}  {path.name}")
        if not ok:
            failed.append(path.name)
            for line in output.splitlines()[-10:]:
                print(f"      {line}")
    print(f"\n{len(files) - len(failed)}/{len(files)} passed")
    if failed:
        print("Failed: " + ", ".join(failed))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
