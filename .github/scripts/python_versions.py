"""Manage the supported Python versions, which are the classifiers in pyproject.toml.

list: print them as JSON, for the matrix in tests.yml.
add: add stable versions that uv can install and that are newer than all of them, and print those."""

import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

PYPROJECT = Path("pyproject.toml")
PREFIX = "Programming Language :: Python :: "


def supported() -> list[tuple[int, int]]:
    classifiers = tomllib.loads(PYPROJECT.read_text())["project"]["classifiers"]
    matches = (re.fullmatch(PREFIX + r"(\d+)\.(\d+)", x) for x in classifiers)
    versions = sorted((int(m[1]), int(m[2])) for m in matches if m)
    if not versions:
        sys.exit("No Python versions found in the classifiers.")
    return versions


def installable() -> set[tuple[int, int]]:
    command = "uv python list --only-downloads --all-versions --output-format json"
    output = subprocess.run(command.split(), check=True, capture_output=True, text=True)
    # A prerelease has a version such as 3.16.0a3, which doesn't match.
    matches = (
        re.fullmatch(r"(\d+)\.(\d+)\.\d+", x["version"])
        for x in json.loads(output.stdout)
        if x["implementation"] == "cpython"
    )
    return {(int(m[1]), int(m[2])) for m in matches if m}


def add() -> list[tuple[int, int]]:
    newest = supported()[-1]
    # A new major version is too big a change to add automatically.
    new = sorted(v for v in installable() if v > newest and v[0] == newest[0])
    line = '    "' + PREFIX + '{}.{}",\n'
    last = line.format(*newest)
    text = PYPROJECT.read_text()
    if text.count(last) != 1:
        sys.exit(f"Expected this line once in pyproject.toml: {last}")
    added = "".join(line.format(*v) for v in new)
    PYPROJECT.write_text(text.replace(last, last + added))
    return new


if __name__ == "__main__":
    match sys.argv[1:]:
        case ["list"]:
            print(json.dumps([f"{a}.{b}" for a, b in supported()]))
        case ["add"]:
            print(" ".join(f"{a}.{b}" for a, b in add()))
        case _:
            sys.exit(__doc__)
