# Author: Praveen Sattaru
import subprocess
import sys
from pathlib import Path


def main():
    if not __debug__:
        raise SystemExit("Assertions disabled. Remove -O, -OO or PYTHONOPTIMIZE.")
    directory = Path(__file__).resolve().parent
    for number in range(1, 51):
        script = directory / f"recipe_{number:02d}.py"
        if script.is_symlink() or not script.is_file():
            raise SystemExit(f"Expected a regular file at {script}")
        result = subprocess.run([sys.executable, "-I", "-B", str(script)])
        if result.returncode:
            raise SystemExit(f"Check failed in {script.name}")
    print("All 50 recipes passed.")


if __name__ == "__main__":
    main()
