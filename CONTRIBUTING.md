# Contributing to sssh

Follow the [build instructions](README.md#build) on Windows or macOS.
Use the [pinned toolchain](rust-toolchain.toml). Before submitting a change, run
the following checks at the repository root.

```sh
python scripts/prepare.py
cargo fmt -- --check
cargo clippy --locked --all-targets -- -D warnings
cargo build --locked --release --bin sssh
python scripts/package.py
```

The package check extracts the archive outside the build tree and compares the
command byte for byte with the release binary. The [native checks](.github/workflows/check.yml)
pass the pinned engine's test executable via `--test-harness` to run first SSH
use and Local and Personal profile selection with that extracted command before
upload. Keep test data, hosts and keystore entries isolated from your workspace.

When updating [Scoplen Engine](https://github.com/scoplen/engine), pin a full
public commit and carry its protocol patches in [Cargo.toml](Cargo.toml).
Keep the default `standalone` feature so the binary contains its own workspace
resources. Commit the updated lockfile. The preparation script checks all three
engine crates and rejects additional dependencies outside the engine lockfile.

Use an SPDX license header for source files. Sign each commit with
`git commit -s` under the [Developer Certificate of Origin](https://developercertificate.org/).
Report vulnerabilities [privately](SECURITY.md).
