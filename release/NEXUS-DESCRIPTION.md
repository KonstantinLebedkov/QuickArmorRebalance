# Unofficial Update - Quick Armor Rebalance

## Description

This unofficial update makes [Quick Armor Rebalance (QAR)](https://www.nexusmods.com/skyrimspecialedition/mods/127967) 1.6.9 usable with Skyrim 1.7.104, SKSE 2.3.1 and Address Library v5. It replaces the native `QuickArmorRebalance.dll` only. The original mod provides its MCM, configuration, integrations and other files.

The DLL was rebuilt from [Xinaths' source](https://github.com/Xinaths/QuickArmorRebalance) with a CommonLibSSE-NG snapshot supporting the updated runtime. This release also fixes a startup failure in the rebuild: the SKSE trampoline is reserved early with enough space for all eight call hooks. No armor balancing rules or user configuration were changed.

## Installation instructions

1. Install Quick Armor Rebalance 1.6.9 and its requirements.
2. Install this update as a separate mod.
3. Make this update win the conflict for `SKSE/Plugins/QuickArmorRebalance.dll`. Keep the original mod's other files.
4. Launch Skyrim 1.7.104 through SKSE 2.3.1.

If replacing the earlier `Fix: Quick Armor Rebalance - Skyrim 1.7.104` package, disable or remove that older DLL overlay so this release is the only provider that wins the DLL conflict. Existing Vortex rules may need to be adjusted manually; the new archive does not automatically transfer them.

## Main features

- Rebuilt SKSE plugin for Skyrim 1.7.104 and Address Library format v5.
- Startup trampoline allocation fixed for the plugin's eight hooks.
- Original QAR gameplay logic, settings and companion files remain with the base mod.
- Includes FOMOD metadata and installer instructions for mod managers.

## Requirements

- Skyrim Special Edition / Anniversary Edition runtime **1.7.104**.
- **SKSE 2.3.1** for that runtime.
- **Address Library for SKSE Plugins**, including the 1.7.104 version library.
- The original **Quick Armor Rebalance 1.6.9** installation and its own requirements.

This build targets 1.7.104; other Skyrim runtimes have not been verified with this DLL.

## Validation

The release DLL and eight hook locations passed offline checks. In the 30 November 2026 game logs, SKSE reports `QuickArmorRebalance.dll ... loaded correctly`; the QAR log proceeds through DAV import, file changes and loot processing. The same SKSE session contains save and subsequent load activity. The previous `SKSE/Trampoline.cpp(164): Failed to handle allocation request` startup failure was not observed in those logs. This confirms startup and the logged initialization path, but does not establish coverage of every QAR editor or armor conversion feature.

## Shout outs

Quick Armor Rebalance was created by [Xinaths](https://github.com/Xinaths). Thanks to the authors of SKSE, Address Library and CommonLibSSE-NG. This is an unofficial update, not an upstream QAR release.
