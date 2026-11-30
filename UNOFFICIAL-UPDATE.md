# Unofficial update for Skyrim 1.7.104

This branch contains the source changes used for **Unofficial Update - Quick Armor Rebalance 1.1.0**. It is based on Xinaths' Quick Armor Rebalance commit `db59088819052f6cf6acbdad42d99b5abcd95221` and is not an upstream release.

The published package replaces only `SKSE/Plugins/QuickArmorRebalance.dll`. Install the original Quick Armor Rebalance 1.6.9 for its other files and make this update's DLL win the file conflict.

## Changes

- Pin CommonLibSSE-NG to `v8.1.0` for Skyrim 1.7.104 and Address Library format v5 support.
- Update the CMake setup and dependencies for the newer CommonLibSSE-NG build.
- Reserve a 256-byte SKSE trampoline before installing any of the plugin's eight call hooks. Later calls to `AllocTrampoline` are removed because they do not enlarge the already created pool.

## Build

Initialize submodules, then configure the project with Visual Studio C++, CMake, Ninja, and vcpkg for `x64-windows-static-md`. Build the Release target. The mod's runtime requirements are Skyrim 1.7.104, SKSE 2.3.1, and the matching Address Library version library.

The published DLL has SHA-256 `5871f3487de05779476aa861c9990d70b3c8aefdf369a857cc8a3866d0e8d18b`. This hash identifies the released binary; it is not a compatibility check or a restriction on rebuilding.

The `release/` directory contains the banner, publication text and a script for building the installable ZIP from a compiled DLL.

The original QAR license and CommonLibSSE-NG licensing terms remain applicable. See the license files in this repository and the [CommonLibSSE-NG repository](https://github.com/alandtse/CommonLibSSE-NG).
