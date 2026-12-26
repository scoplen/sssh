# Scoplen CLI principles

Scoplen is a Plystra project maintained by the Scoplen team.

- Use the same workspace, host trust, credential and authorization policies as the desktop.
- Keep local SSH independent of hosted sign-in.
- Keep diagnostic output separate from command output. Never infer success from a lost connection.
- Package the native command separately. Avoid changing any desktop-managed files.
- Build from a single checkout against a pinned public [Scoplen Engine](https://github.com/scoplen/engine).
- Verify the extracted release on the target operating system and record distribution limits.

Run the [contributor checks](CONTRIBUTING.md) and review [native CI](.github/workflows/check.yml).
