// SPDX-License-Identifier: Apache-2.0
//! Standalone Scoplen CLI. The engine runs in this process and shares the desktop trust policy.

use std::process::ExitCode;

fn main() -> ExitCode {
    scoplen_engine::cli::run(env!("CARGO_PKG_VERSION"))
}
