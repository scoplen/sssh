"""Resolve the standalone target from the public engine's exact dependency set."""

import shutil
import subprocess
import tomllib
from pathlib import Path


def load(path):
    return tomllib.loads(Path(path).read_text(encoding="utf-8"))


def dependencies(path):
    return {
        (pkg["name"], pkg["version"], pkg.get("source"), pkg.get("checksum"))
        for pkg in load(path)["package"]
    }


if load("Cargo.toml")["patch"] != load("engine/Cargo.toml")["patch"]:
    raise SystemExit("The client and standalone protocol patches differ")
lock = Path("Cargo.lock")
if not lock.exists():
    shutil.copyfile("engine/Cargo.lock", lock)
subprocess.run(["cargo", "tree", "--depth", "0"], check=True)
extra = dependencies(lock) - dependencies("engine/Cargo.lock")
cli = load("Cargo.toml")["package"]
if extra != {(cli["name"], cli["version"], None, None)}:
    raise SystemExit("Unexpected dependency outside the pinned client lockfile")
