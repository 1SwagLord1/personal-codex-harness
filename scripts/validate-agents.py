#!/usr/bin/env python3
"""Validate the standalone Personal Engineering role definitions."""
from __future__ import annotations

import sys
import tomllib
from pathlib import Path

NAMES = {
    "pe-explorer", "pe-architect", "pe-implementer",
    "pe-diagnostician", "pe-reviewer", "pe-verifier",
}
FIELDS = {"name", "description", "developer_instructions"}


def validate(directory: Path) -> None:
    files = list(directory.rglob("*.toml"))
    if {f.stem for f in files} != NAMES or len(files) != len(NAMES):
        raise ValueError(f"{directory}: expected exactly {sorted(NAMES)}")
    for path in files:
        if path.parent != directory or path.is_symlink() or not path.is_file():
            raise ValueError(f"{path}: expected a regular file at the top level")
        try:
            with path.open("rb") as stream:
                data = tomllib.load(stream)
        except tomllib.TOMLDecodeError as error:
            raise ValueError(f"{path}: {error}") from error
        if set(data) != FIELDS:
            raise ValueError(f"{path}: expected only {sorted(FIELDS)}")
        if data["name"] != path.stem:
            raise ValueError(f"{path}: name must match filename")
        for field in FIELDS:
            if not isinstance(data[field], str) or not data[field].strip():
                raise ValueError(f"{path}: {field} must be a non-empty string")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: validate-agents.py DIRECTORY")
    try:
        validate(Path(sys.argv[1]))
    except (OSError, ValueError) as error:
        raise SystemExit(str(error))
    print(f"Validated {len(NAMES)} standalone agent definitions")
