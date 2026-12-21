#!/usr/bin/env python3
"""Create dist/TI-Nspire-Python-Link-python.7z.

The archive holds only what is needed to run the program from source with a
virtual environment (launch.sh / launch-offline-libraries.sh), plus the two
simplified READMEs. It is not tied to an operating system. Standard library
only; the archive is written by 7-Zip (Ultra compression): the SEVENZIP
variable names its program, otherwise script/7zip.sh provides it.
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOP = "TI-Nspire-Python-Link"
OUT = ROOT / "dist" / "TI-Nspire-Python-Link-python.7z"
STAGE = ROOT / "build" / "python"

EXECUTABLE = {"launch.sh", "launch-offline-libraries.sh"}


def collect():
    """Return (files, dirs): files = {archive path: source}, dirs = set."""
    files = {"main.py": ROOT / "main.py"}
    for src in (ROOT / "link").rglob("*.py"):
        if "__pycache__" in src.parts:
            continue
        files[src.relative_to(ROOT).as_posix()] = src
    for name in ("requirements.txt", "LICENSE", "launch.sh",
                 "launch-offline-libraries.sh"):
        files[name] = ROOT / name
    files["69-ti-nspire-python-link.rules"] = (
        ROOT / "script" / "linux" / "69-ti-nspire-python-link.rules")
    files["README.md"] = ROOT / "script" / "python" / "README.md"
    files["README-it.md"] = ROOT / "script" / "python" / "README-it.md"
    for name in ("README-OFFLINE.md", "README-OFFLINE-it.md"):
        files[f"offline/{name}"] = ROOT / "offline" / name

    missing = [str(p) for p in files.values() if not p.is_file()]
    if missing:
        sys.exit("Error: missing files:\n  " + "\n  ".join(missing))

    dirs = {"offline", "offline/libraries"}
    for rel in files:
        parent = Path(rel).parent
        while parent != Path("."):
            dirs.add(parent.as_posix())
            parent = parent.parent
    return files, dirs


def sevenzip():
    program = os.environ.get("SEVENZIP")
    if program:
        return program
    result = subprocess.run(["bash", str(ROOT / "script" / "7zip.sh")],
                            check=True, stdout=subprocess.PIPE, text=True)
    return result.stdout.strip()


def main():
    files, dirs = collect()
    # The package is assembled in build/python first: 7-Zip stores the files
    # with their permissions (the launch scripts stay executable).
    top = STAGE / TOP
    shutil.rmtree(STAGE, ignore_errors=True)
    for rel in sorted(dirs):
        (top / rel).mkdir(parents=True, exist_ok=True)
    top.mkdir(parents=True, exist_ok=True)
    for rel, src in files.items():
        dest = top / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)
        os.chmod(dest, 0o755 if rel in EXECUTABLE else 0o644)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    if OUT.exists():
        OUT.unlink()
    subprocess.run([sevenzip(), "a", "-t7z", "-mx=9", "-bd", str(OUT), TOP],
                   cwd=STAGE, check=True, stdout=subprocess.DEVNULL)
    print(OUT)


if __name__ == "__main__":
    main()
