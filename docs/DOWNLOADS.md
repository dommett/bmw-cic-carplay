# Files, provenance and USB preparation

[Golden path](../README.md) | [Troubleshooting](TROUBLESHOOTING.md) | [Vehicle reports](COMPATIBILITY.md)

Snapshot: **18 December 2026**. The official **2026.12.15** release was published **16 December, 20:46 UTC**. The author's old `wdijahah/bmw-cic-androidauto` URL redirects to **`wdijahah/bmw-cic-mmi`**. Prefer its release assets over forum mirrors; filenames alone are not immutable release identifiers.

## Download list

| File | Needed? | Source and purpose |
|---|---|---|
| [`cic_cpl-2026.12.15.zip`](https://github.com/wdijahah/bmw-cic-mmi/releases/download/2026.12.15/cic_cpl-2026.12.15.zip) | **Yes** | Official full installer; [author announcement](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146625), [release notes](https://github.com/wdijahah/bmw-cic-mmi/releases/tag/2026.12.15). Adds mirroring, button remapping, F-series wheel support, Asia-process handling and two profiles (20 total). |
| `certificate.p7b` + `identity.pk8` in `MFI` | **Yes, for first connection** | Not included in the installer. See [identity requirements](#mfi-identity). An already installed identity can be retained during an update. |
| [`cic_cpl-recovery.zip`](https://github.com/wdijahah/bmw-cic-mmi/releases/download/2026.12.15/cic_cpl-recovery.zip) | **Keep before installing** | Recovery from the same GitHub release. **Different bytes from 12.14 despite the same filename/length. Not an installer or full backup.** [Use separately](TROUBLESHOOTING.md#uninstall-or-recover). |
| [`cic_cpl-fs0.zip`](https://github.com/wdijahah/bmw-cic-mmi/releases/download/2026.12.15/cic_cpl-fs0.zip) | Maintainer-guided diagnostics only | Read-only on CIC flash; writes diagnostic/dump files to USB and requests a reboot. **Not a firmware updater or CarPlay installer.** [Extraction procedure](TROUBLESHOOTING.md#diagnostic-extraction-for-a-missing-profile). |
| [`Wireless-CarPlay-Pi.zip`](https://spoolstreet.com/attachments/wireless-carplay-pi-zip.118066/) | Optional alternative wireless route | pvalerio's [original post](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146205): Pi Zero 2 W scripts and README, tested on E89. Inspected 16 December; includes a **12.14-only** mirroring overlay. **Do not apply that library to 12.15 or for ordinary wireless CP.** [Setup](SOURCES.md#raspberry-pi-zero-2-w-alternative). |
| [`cic_cpl-2026.12.11.zip`](https://spoolstreet.com/attachments/cic_cpl-2026-12-11-zip.117940/) / [`CPL.zip`](https://spoolstreet.com/attachments/cpl-zip.117974/) | Historical only | Old author base and rmrbpt's [iPhone 17/iOS 27.2.1 connection patch](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146261). The NTB16 fix is included from 12.14 onward. **Do not overlay the old library on 12.15.** |
| [`icons.zip`](https://spoolstreet.com/attachments/icons-zip.118006/) | Optional cosmetic change | Community replacement exit icons, [post 401](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146383). Base installer already contains icons; not required. |
| [`cic_version.zip`](https://spoolstreet.com/attachments/cic_version-zip.117935/) | Maintainer-guided diagnostics only | Author's firmware/DSP extraction utility, [post 137](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146063). Not CarPlay. Keep separate from installation media. |
| [`extract_fs0.zip`](https://spoolstreet.com/attachments/extract_fs0-zip.117954/) | Optional desktop analysis | fs0 extraction script, [post 199](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146136). Not needed on the car. |
| [CIC-Info Windows v0.1.0](https://github.com/snusbandit/cic-info-win/releases/tag/v0.1.0) / [source](https://github.com/snusbandit/cic-info-win) | Optional F-series version check, **before installation** | Windows 64-bit + OBDLink EX; author link in [post 405](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146387). Read-only diagnostic program, **not a coder or E-series tool**. Its readiness mapping does not prove an exact profile exists. [Procedure and limits](TROUBLESHOOTING.md#optional-f-series-windows-version-check). |

The three official 12.15 ZIPs were downloaded and inspected as inert data, **not executed**; 12.14 and the Pi archive were inspected in the previous check. Neither full installer nor Pi ZIP includes an MFi identity. Icons and older diagnostic archives above were identified from their posts, not independently exercised. Avoid old all-in-one packages: their profile overlays can regress other builds, and some bundled identities must not be copied indiscriminately ([guide author's correction](https://spoolstreet.com/threads/apple-carplay-running-on-cic-native.11739/post-146431)).

## Observed hashes

| Exact download / status | Bytes | SHA-256 |
|---|---:|---|
| `cic_cpl-2026.12.15.zip` (GitHub) | 2,343,481 | `67d7f73034ffdf02eb4101325b0a7a7abb36d909a988e414a950cbbf5a6884a2` |
| `cic_cpl-recovery.zip` (GitHub **2026.12.15**) | 17,889 | `c6a4d290e61107c18681a9841e371773d49c28a1c8f2bf2184162ee658a45be0` |
| `cic_cpl-fs0.zip` (GitHub **2026.12.15**) | 25,699 | `3eee02aaebcaf94b176879b75995473846a14c64927e1914139dc05689efdfb1` |
| [`cic_cpl-2026.12.14.zip`](https://github.com/wdijahah/bmw-cic-mmi/releases/download/2026.12.14/cic_cpl-2026.12.14.zip) (historical) | 2,000,107 | `7f9cf3f7226cb83b4ab7f797c1438519595d714cd4533a9e722067cbbb93b324` |
| `Wireless-CarPlay-Pi.zip` (author's attachment **118066**) | 1,499,539 | `53f8bfbf9907439f0996f6990aa6cba862065ec20270680ba3894f5344e521ae` |
| `cic_cpl-2026.12.11.zip` (historical) | 1,167,276 | `b523d03d83beb78c3ea9e88587f913b81bcf06d2a1384bc07acc1c5a9becc098` |
| `CPL.zip` (historical 12.11 overlay) | 697,536 | `2d009e8886e2d56ca18ac58c6fb7f0107c770c88fb0f4dbb69380636c48b6cee` |

Historical [12.14 recovery](https://github.com/wdijahah/bmw-cic-mmi/releases/download/2026.12.14/cic_cpl-recovery.zip): 17,889 bytes, SHA-256 `6807869920483744ae688d88753049a208abc94ff31e8d2545537c4f30f5b227`; [12.14 fs0](https://github.com/wdijahah/bmw-cic-mmi/releases/download/2026.12.14/cic_cpl-fs0.zip): 25,472 bytes, SHA-256 `8bb88dcda46a9ed0199382da8259ddc1ca6014f80271bca32344d596da6ee0f7`. Older [forum recovery 117922](https://spoolstreet.com/attachments/cic_cpl-recovery-zip.117922/): 5,687 bytes, SHA-256 `44636f3485909bb0c4f8c24ba1effa81c55c6183b1e911390326068bd373d242`. These duplicate-name historical assets are excluded from `SHA256SUMS`; its recovery/fs0 entries mean **only GitHub 12.15**.

Machine-readable copy: [SHA256SUMS](../SHA256SUMS). These are **locally observed fingerprints**, not author-signed checksums or a security endorsement. If different, check whether the author replaced the attachment; do not assume the same version string means the same bytes.

The 12.14 and 12.15 recovery ZIPs have identical names and sizes but different hashes. Compare both downloads with the **12.15** rows before extracting. Stop if either differs.

From the downloads directory on macOS, run

```sh
shasum -a 256 cic_cpl-2026.12.15.zip cic_cpl-recovery.zip
```

In Windows PowerShell, run

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath '.\cic_cpl-2026.12.15.zip'
Get-FileHash -Algorithm SHA256 -LiteralPath '.\cic_cpl-recovery.zip'
# Optional diagnostic ZIP
Get-FileHash -Algorithm SHA256 -LiteralPath '.\cic_cpl-fs0.zip'
```

## Exact installer layout

Extract the full installer without renaming or editing its scripts. At the FAT32 stick's root:

```text
USB:\
  copie_scr.sh
  VERSION                         # contains 2026.12.15
  CPL\
    CPPlugin.manifest
    CPPlugin.so
    CPPlugin.xml
    auxsrc
    cicaalive
    dspload
    fw\
      rtl8821c_config.bin
      rtl8821c_fw.bin
      rtw8821c_fw.bin
    h264blob.bin
    h264blob_2026684.bin
    h264blob_2362232.bin
    h264blob_2362340.bin
    h264blob_2363004.bin
    install.sh
    libcicplay.so
  CPLSET\
    autostart.off
    buttons.txt
    drive.txt
    logs.on
    maxfps.txt
    mirror.on
    name.txt
    switches.list
  ICONS\
    icon_104.png
    icon_156.png
    icon_256.png
  MFI\                            # you supply this directory
    certificate.p7b
    identity.pk8
```

This layout was verified against the GitHub 12.15 archive; license/notice files are omitted from this diagram, not from the stick. Do not place an extra `cic_cpl-2026.12.15` directory above it. `CPLOGS` and install/diagnostic reports are **outputs**, not missing download folders. There is no separate required `HMI` folder; late-thread advice saying HMI was corrected to MFI ([discussion](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-22)).

Use a spare, empty FAT32 stick; preserve any existing files before formatting it. Older USB 2.0 sticks sometimes work when newer ones do not; there is **no demonstrated universal capacity limit** ([post 63](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-145907)). Do not mix recovery's root script with the installer's: they have the same filename and opposite purposes.

### MFi identity

The installer explicitly expects `MFI\certificate.p7b` and `MFI\identity.pk8` (PKCS#8 DER private key). Without an existing identity or both supplied files it logs:

```text
WARNING no MFI/ on the stick and none installed: CarPlay will not connect
```

The forum points to [Roylyl/MacPlay](https://github.com/Roylyl/MacPlay), but that project's [provenance notice](https://github.com/Roylyl/MacPlay/blob/main/assets/authentication/SOURCE.txt) says its experimental identity came from DiPlay 0.2.6; redistribution authorization has not been independently confirmed, and its code license does not grant rights to the identity or imply Apple/MFi certification. **Use only identity material you are authorized to use. It is not supplied or mirrored here.** This remains a real prerequisite, not something the installer generates.

Avoid GitHub page "Save as": it can save HTML with the correct-looking extension. Use the actual binary download for an authorized file and check it is not HTML. Users found approximately 164 KB HTML pages where small binary identity files were expected; Explorer's rounded "1 KB" is not a validation method ([post 246](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146189), [post 325](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146277)). Never publish the key, include it in a bug report, or commit it to Git.

### Applying the optional connection patch

**Historical 12.11 branch only.** `CPL.zip` replaces only `CPL\libcicplay.so` in a fresh copy of the old full installer; it cannot install independently. Both old libraries were 1,280,764 bytes, so size does not identify the patch.

**For a current install use official 12.15 instead.** It retains the NTB16 connection fix ([wdijahah/bmw-cic-mmi#4](https://github.com/wdijahah/bmw-cic-mmi/pull/4)). Do not downgrade its library with `CPL.zip`, the old all-in-one profile overlay, or a mirroring patch intended for a different version.

## Settings and controls

Verified **12.15** defaults: `drive.txt = 0`, `maxfps.txt = 25`, `autostart.off = 1`, `logs.on = 1`, `name.txt = BMW`, **`mirror.on` present**. `procs.on` and `txbatch.on` are **not shipped by default**; do not carry old switches forward blindly. RHD uses `drive.txt = 1`; change optional auto-open in the CarPlay menu. Mirroring requires the supported wireless dongle, not a cable; remove `CPLSET\mirror.on` and reinstall to disable it. [Tagged settings](https://github.com/wdijahah/bmw-cic-mmi/blob/2026.12.15/cpl/README.md).

The installer treats some settings as set-only, others as synchronized switches; a missing file does **not** consistently mean "turn off." Removing `CPLSET\logs.on` does not disable previously enabled logging; use the menu's logging control and check status. Likewise, removing **`buttons.txt` does not reset installed mappings**: edit the supplied mappings explicitly and reinstall. `mirror.on` is synchronized, unlike those set-only files. Re-inserting an unchanged installer can restore its supplied settings.

For missing call/Siri audio only, add an **empty** `CPLSET\nosvs.on` and reinstall ([tagged troubleshooting](https://github.com/wdijahah/bmw-cic-mmi/blob/2026.12.15/cpl/README.md#troubleshooting)). It is not a default switch or a guarantee of echo-free calls. **Do not enable `aecrec.on`/`aecrec.all` casually:** they record both sides of the next/every call. Recording requires appropriate consent and legal authorization; recordings must not be uploaded with routine logs.

| Control | Reported action in updated package |
|---|---|
| MENU | CarPlay home/widgets, not exit to CIC |
| TEL / NAV / CD-MEDIA | CarPlay phone / navigation / media |
| OPTIONS or exit icon | Return to CIC |
| RADIO | Return to factory radio; not simultaneous background FM in CarPlay |
| F-series steering wheel turn / short press | Track skip / play-pause while CP is the audio source |

`CPLSET\buttons.txt` defaults are `menu=home`, `option=cic_home`, `media=now_playing`, `radio=stock`, `tel=phone`, `nav=maps`, `mfl_voice=siri`, `mfl_tel=call`, `mfl_skip=skip`, `panel_skip=skip`, `mfl_wheel=skip`, `mfl_wheel_press=play_pause`. Edit supported mappings, not the binaries. The later `mfl_wheel_inverted` option is **not in 12.15**.

Sources: [12.15 tagged controls](https://github.com/wdijahah/bmw-cic-mmi/blob/2026.12.15/cpl/README.md), [wheel test](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146670), [later inversion change](https://github.com/wdijahah/bmw-cic-mmi/pull/13), [post 224](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146163). Controller tilt-to-sidebar support is not established; do not assume every gesture works.

## What installation changes

Static inspection of the release's `CPL\install.sh` and the tagged root-script plaintext shows:

- Flash: plugin under `/mnt/EFS_RO/Hmi/data/ro/Plugins/CPL`; alternate per-user plugin metadata where present.
- HDD: runtime, identity, icons, settings and generated DSP image under `/mnt/hbdebug/cpl`.
- The generated DSP image is built from the car's own image. The original factory DSP image is not overwritten by this script.
- Wireless firmware is copied into `/mnt/hbdebug/cpl/fw`.
- Logs go to `CPLINSTALL.TXT`, `CICINFO.TXT` and `CPLOGS\<n>`. The current `cpl_info` does not extract HmiMain; use the separate diagnostic stick if requested.
- A changed installation requests one reboot; an unchanged run reports `UP_TO_DATE_NO_REBOOT`.

**This is not a no-write modification or an all-or-nothing transaction.** A failure can leave earlier changes installed; `CPL_INSTALL_STOPPED` explicitly warns of that. The 12.15 low-space flash fallback can remove an old file before retrying its copy, so an error saying "old files left in place" is not a guarantee. Keep recovery separate and do not infer success from the existence of the menu.

Source: [tagged install script](https://github.com/wdijahah/bmw-cic-mmi/blob/2026.12.15/cpl/installer/cpl_install.sh) and [root script plaintext](https://github.com/wdijahah/bmw-cic-mmi/blob/2026.12.15/cpl/installer/copie_scr.plain.sh), cross-checked against the archive's install script/settings. This is static inspection, not a full binary audit or vehicle test.
