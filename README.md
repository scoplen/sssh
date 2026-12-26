# sssh · Scoplen CLI

Use the SSH logins saved in your Scoplen workspace from a terminal.
The standalone executable links the native Scoplen engine. Ordinary connections,
profile selection and inventory queries run without launching the desktop app.

**Exploration · Active maintenance**

Windows x64 and macOS on Apple silicon and Intel.

## Install

The desktop installer already includes `sssh`. Use one installation on your
PATH. On Windows check `Get-Command sssh -All`. On macOS check `type -a sssh`.
Do not overwrite a desktop-managed executable or symlink.

### Homebrew on macOS

The preview is distributed through Scoplen's tap. On Homebrew 6 or later,
set it up once and trust only the `sssh` formula.

```sh
brew tap scoplen/tap
brew trust --formula scoplen/tap/sssh
```

Then use the short name.

```sh
brew install sssh
sssh --version
brew test sssh
```

You can also install directly with `brew install scoplen/tap/sssh`.
Use `brew upgrade sssh` to update and `brew uninstall sssh` to remove it.

### Windows and macOS archives

Download the archive for your processor from [Releases](https://github.com/scoplen/sssh/releases).
Verify the SHA-256 checksum, extract into a new directory and run
`./sssh --version` there (PowerShell uses `.\sssh.exe --version`).
These preview archives have no publisher signature or notarization.
Follow your operating system's security policy.

## Get started

```sh
sssh --help
sssh workspace list
sssh workspace describe inventory_hosts
```

Those commands work without signing in or opening a data directory.
Set up your Local workspace, save a Login and check the host key in Scoplen
before connecting. A new CLI installation does not create credentials,
trust an unknown host or enroll a second device.

```sh
sssh profile list --json
sssh host list --profile local
sssh build
sssh build uptime
```

Replace `build` with a saved target. Use a Login ID when several logins match.
For a Personal workspace, pass `--profile <profile-uuid>` before the target.
Use the device-local `id` from `sssh profile list --json`. Named targets use
Local unless you specify a profile or set `SPL_CLI_PROFILE`.

In builds from this checkout, run `sssh` in a terminal to choose a workspace
and a saved Login. Run `sssh --profile <profile-uuid>` to skip the workspace
prompt. Press Enter at either prompt to cancel.

Remote commands run once. Check remote state before retrying after a disconnect.
The desktop can stay open for normal SSH use. Close it before using
`workspace run` or `workspace shell`, which require a graphical session
and the native WebView runtime.

[Command reference](https://github.com/scoplen/client/blob/746850f7cec4d6306dc0b98466a9ce0b8736bff8/docs/cli.md) ·
[Scoplen](https://scoplen.com/) · [Security](https://github.com/scoplen/client/security/policy)

## Build

Install the [native build prerequisites](https://github.com/scoplen/client/blob/746850f7cec4d6306dc0b98466a9ce0b8736bff8/docs/development.md),
Python 3.12+, Node 24.16.0 and pnpm 11.5.1. The public `engine` submodule
pins the client, protocol patches and dependency locks.

```sh
git clone --recurse-submodules https://github.com/scoplen/sssh.git
cd sssh
pnpm --dir engine install --frozen-lockfile
pnpm --dir engine --filter @scoplen/app build
python scripts/prepare.py
cargo build --locked --release --bin sssh
python scripts/package.py
```

The archive contains one native executable, this guide and the [Apache 2.0 license](LICENSE).
