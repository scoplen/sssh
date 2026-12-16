// SPDX-License-Identifier: Apache-2.0

fn main() {
    // The final executable must link Common Controls v6, including for CLI-only invocations.
    if std::env::var("CARGO_CFG_TARGET_ENV").as_deref() == Ok("msvc") {
        let manifest = std::path::Path::new(env!("CARGO_MANIFEST_DIR"))
            .join("engine/src-tauri/windows-app-manifest.xml");
        println!("cargo:rerun-if-changed={}", manifest.display());
        println!("cargo:rustc-link-arg=/MANIFEST:EMBED");
        println!("cargo:rustc-link-arg=/MANIFESTINPUT:{}", manifest.display());

        // tauri-build 2.7.1 shadows msvcrt.lib in the engine's native search path.
        // Cargo does not propagate the matching link arguments to this binary.
        for library in [
            "libvcruntimed",
            "vcruntime",
            "vcruntimed",
            "libcmtd",
            "msvcrt",
            "msvcrtd",
            "libucrt",
            "libucrtd",
        ] {
            println!("cargo:rustc-link-arg=/NODEFAULTLIB:{library}.lib");
        }
        for library in ["libcmt", "libvcruntime", "ucrt"] {
            println!("cargo:rustc-link-arg=/DEFAULTLIB:{library}.lib");
        }
    }
}
