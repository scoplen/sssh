// SPDX-License-Identifier: Apache-2.0
//! Standalone Scoplen CLI. The engine runs in this process and shares the desktop trust policy.

use std::process::ExitCode;

fn main() -> ExitCode {
    if matches!(
        std::env::args_os()
            .nth(1)
            .as_deref()
            .and_then(|s| s.to_str()),
        Some("-V" | "--version")
    ) {
        println!("sssh {}", env!("CARGO_PKG_VERSION"));
        return ExitCode::SUCCESS;
    }
    scoplen_client_app::cli::run()
}
