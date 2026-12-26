"""Package the command and test the extracted copy with an isolated data directory."""

import json
import os
import platform
import subprocess
import tarfile
import tempfile
import tomllib
import zipfile
from pathlib import Path

version = tomllib.loads(Path("Cargo.toml").read_text())["package"]["version"]
system = {"Darwin": "darwin", "Windows": "windows"}[platform.system()]
arch = {"amd64": "amd64", "x86_64": "amd64", "arm64": "arm64"}[platform.machine().lower()]
name = "sssh.exe" if system == "windows" else "sssh"
files = [Path("target/release") / name, Path("LICENSE"), Path("README.md")]
out = Path("dist")
out.mkdir(exist_ok=True)
stem = f"sssh-v{version}-{system}-{arch}"

with tempfile.TemporaryDirectory() as temp:
    if system == "windows":
        with zipfile.ZipFile(out / (stem + ".zip"), "w", zipfile.ZIP_DEFLATED) as archive:
            for path in files:
                archive.write(path, path.name)
            archive.extractall(temp)
    else:
        with tarfile.open(out / (stem + ".tar.gz"), "w:gz") as archive:
            for path in files:
                archive.add(path, arcname=path.name)
        with tarfile.open(out / (stem + ".tar.gz")) as archive:
            archive.extractall(temp, filter="data")

    binary = Path(temp) / name
    data = Path(temp) / "empty"
    data.mkdir()

    def run(*args, status=0):
        p = subprocess.run([binary, *args], cwd=temp, env=dict(os.environ, SPL_DATA_DIR=str(data)),
                           capture_output=True, timeout=60, encoding="utf-8")
        if p.returncode != status:
            raise SystemExit(f"{args} returned {p.returncode}, expected {status}")
        return p.stdout

    assert run("--version").strip() == f"sssh {version}"
    help_text = run("--help")
    for command in ("init", "host add", "host trust", "profile list"):
        assert f"sssh {command}" in help_text
    assert "inventory_hosts" in json.loads(run("workspace", "list"))["operations"]
    assert json.loads(run("workspace", "describe", "inventory_hosts"))["op"] == "inventory_hosts"
    run("profile", "list", "--unknown", status=2)
    run("init", "--unknown", status=2)
    run("host", "add", "--address", "example.test", "--user", "qa", status=2)
    run("host", "trust", "build", status=2)
    assert not list(data.iterdir())
    print(f"Verified {stem}")
