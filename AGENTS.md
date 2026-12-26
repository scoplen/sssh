# Repository guidance

Follow the [CLI principles](PROJECT_PRINCIPLES.md) and [contributor checks](CONTRIBUTING.md).
This repository owns the standalone binary, native linking and archive verification.
Keep shared command behavior in [Scoplen Engine](https://github.com/scoplen/engine).
Retain exact public Cargo revisions and a build that works from this checkout alone.

Use the pinned Rust toolchain and rustfmt. Test the actual executable with disposable
workspace data and test keys. Keep credentials, host data and native keystore entries
out of output, fixtures and commits. Update the [usage guide](README.md) when commands
or installation requirements change. Sign off commits under the DCO.
