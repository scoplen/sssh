# sssh · Scoplen CLI

Connect over SSH from a terminal on Windows or macOS. The standalone command and
the desktop app use the same [Scoplen Engine](https://github.com/scoplen/engine).
You can use a Local workspace without a desktop installation or a Scoplen account.

**Exploration · Active maintenance**

Windows x64 and macOS on Apple silicon and Intel.

## Install

The published 0.1.1 preview requires an existing workspace. To set up a first
connection entirely in the terminal, [build this checkout](#build).

The desktop installer also includes `sssh`. Use one installation on your
PATH. On Windows check `Get-Command sssh -All`. On macOS check `type -a sssh`.
Do not overwrite a desktop-managed executable or symlink. If the macOS desktop
installer already manages `/usr/local/bin/sssh` and your Homebrew prefix is
`/usr/local`, use an archive in a separate directory and run it by absolute path.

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

## First connection

Check `sssh --help` for `init`, `host add` and `host trust`. Replace the example
address, username and SSH key path below. Obtain the server's complete OpenSSH
SHA256 host fingerprint from its administrator over a separate trusted channel.
Replace `SHA256:...` with that exact fingerprint.

```sh
sssh init
sssh host add --name build --address build.example.org --user qa --identity-file ./id_ed25519
sssh host trust build --fingerprint SHA256:...
sssh build uptime
sssh build
```

Add `--port 2222` to `host add` for a nonstandard SSH port. The command imports
the contents of an unencrypted private key into the encrypted Local workspace.
For password authentication, replace `--identity-file ./id_ed25519` with
`--password-stdin` and pipe the exact UTF-8 bytes from a secret manager.
Newlines count. Never put a password on the command line.

`host trust` verifies only the first key for a direct Local Login. It checks
the server before sending login credentials. Stop and investigate a changed
or revoked key rather than creating a new Host to bypass the warning.

`init`, `host add` and `host trust` need exclusive access to Local. Close other
workspace sessions first. To add a passphrase when creating Local, pass
`--passphrase-file <path>` to `init` and supply the same file for subsequent
commands. Protect this file as a secret. Repeating `init` will not reset a
workspace or change an existing passphrase. Use `--json` for structured output.

## Saved logins

```sh
sssh profile list --json
sssh host list --profile local
sssh workspace list
sssh workspace describe inventory_hosts
```

Use a Login ID instead of `build` when several logins match.
For a Personal workspace, pass `--profile <profile-uuid>` before the target.
Use the device-local `id` from `sssh profile list --json`. Named targets use
Local unless you specify a profile or set `SPL_CLI_PROFILE`. If the default
is Personal, explicitly pass `--profile local` for setup commands.

In builds from this checkout, run `sssh` in a terminal to choose a workspace
and a saved Login. Run `sssh --profile <profile-uuid>` to skip the workspace
prompt. Press Enter at either prompt to cancel.

Remote commands run once and return the remote exit status. Check remote state
before retrying after a disconnect. Local setup errors return 1, invalid usage
returns 2, cancellation returns 3 and SSH failures return 255. Remote commands
can also return these codes, so check standard error for diagnostics.
The desktop can stay open for normal SSH use. Close it before using
`workspace run` or `workspace shell`, which require a graphical session
and the native WebView runtime. Listing and describing operations work without
opening a workspace or WebView.

[Scoplen](https://scoplen.com/) · [Security](https://github.com/scoplen/sssh/security/policy) · [Contributing](https://github.com/scoplen/sssh/blob/main/CONTRIBUTING.md)

## Build

Install Rust via rustup, the [native prerequisites](https://v2.tauri.app/start/prerequisites/)
for Windows or macOS and Python 3.12+. Windows builds also need native Perl
with `IPC::Cmd` for vendored OpenSSL. Cargo fetches the pinned public engine
and protocol libraries. No frontend build or sibling repository is needed.

```sh
git clone https://github.com/scoplen/sssh.git
cd sssh
python scripts/prepare.py
cargo build --locked --release --bin sssh
python scripts/package.py
```

Check `./target/release/sssh --help` (PowerShell uses `.\target\release\sssh.exe --help`)
for the setup commands. A preview already on PATH may have the same version number.

The archive contains one native executable, this guide and the [Apache 2.0 license](LICENSE).
