# Publication materials

The installable release on [Nexus Mods](https://www.nexusmods.com/skyrimspecialedition/mods/201174) is version 1.1.0. The `unofficial-update-1.7.104` branch contains the source changes used to build its DLL.

After a Release build, create the DLL overlay ZIP with:

```sh
python release/build_package.py --dll path/to/QuickArmorRebalance.dll --output Unofficial-Update-Quick-Armor-Rebalance-1.1.0.zip
```

The archive contains the compiled DLL, FOMOD installer, Vortex metadata, banner and license texts. It does not include the original mod's MCM or configuration files; install Quick Armor Rebalance 1.6.9 separately.

The published DLL's SHA-256 is `5871f3487de05779476aa861c9990d70b3c8aefdf369a857cc8a3866d0e8d18b`. A local package reconstruction from that DLL was compared with the published ZIP: every archive entry has identical bytes. ZIP container bytes may differ because of timestamps and compression metadata.

`NEXUS-DESCRIPTION.md` and `NEXUS-CREDITS.md` are publication copy. The live page may contain editorial differences.
