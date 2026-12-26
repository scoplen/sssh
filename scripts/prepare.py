"""Verify the standalone lock against the exact public engine revision."""

import json
import os
import re
import subprocess
import tomllib
from pathlib import Path


def load(path):
    return tomllib.loads(Path(path).read_text(encoding="utf-8"))


def dependencies(path, source=None):
    return {
        (
            pkg["name"],
            pkg["version"],
            None if pkg.get("source") == source else pkg.get("source"),
            pkg.get("checksum"),
        )
        for pkg in load(path)["package"]
    }


manifest = load("Cargo.toml")
if Path(".gitmodules").exists() or set(manifest["dependencies"]) != {"scoplen-engine"}:
    raise SystemExit("The standalone CLI must build directly against Scoplen Engine")
pin = manifest["dependencies"]["scoplen-engine"]
if pin["git"] != "https://github.com/scoplen/engine.git" or not re.fullmatch(
    r"[0-9a-f]{40}", pin["rev"]
):
    raise SystemExit("Use a full public Scoplen engine revision")
source = f"git+{pin['git']}?rev={pin['rev']}#{pin['rev']}"
metadata = json.loads(
    subprocess.check_output(["cargo", "metadata", "--locked", "--format-version", "1"])
)
for package in metadata["packages"]:
    if package["name"] == "scoplen-client-app" or (
        package["source"] is None and package["name"] != manifest["package"]["name"]
    ):
        raise SystemExit("The standalone CLI cannot depend on the desktop app or local checkouts")


def engine_manifest(name):
    matches = [pkg for pkg in metadata["packages"] if pkg["name"] == name]
    if len(matches) != 1 or matches[0]["source"] != source:
        raise SystemExit(f"{name} must come from the pinned engine")
    if name == "scoplen-engine":
        node = next(n for n in metadata["resolve"]["nodes"] if n["id"] == matches[0]["id"])
        if "standalone" not in node["features"]:
            raise SystemExit("The standalone CLI must include its own native workspace context")
    return Path(matches[0]["manifest_path"])


core = engine_manifest("scoplen-client-core")
platform = engine_manifest("scoplen-client-platform")
engine = engine_manifest("scoplen-engine")
root = engine.parents[2]
if core.parents[2] != root or platform.parents[2] != root:
    raise SystemExit("All engine crates must resolve to the same checkout")
if manifest["patch"] != load(root / "Cargo.toml")["patch"]:
    raise SystemExit("The engine and standalone protocol patches differ")
extra = dependencies("Cargo.lock", source) - dependencies(root / "Cargo.lock")
cli = manifest["package"]
if extra != {(cli["name"], cli["version"], None, None)}:
    raise SystemExit("Unexpected dependency outside the pinned engine lockfile")
if output := os.environ.get("GITHUB_OUTPUT"):
    with open(output, "a", encoding="utf-8") as stream:
        print(f"core_manifest={core}", file=stream)
print(f"Verified Scoplen engine {pin['rev']}")
