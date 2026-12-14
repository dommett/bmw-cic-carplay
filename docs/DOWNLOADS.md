# Files, provenance and USB preparation

[Golden path](../README.md) | [Troubleshooting](TROUBLESHOOTING.md) | [Vehicle reports](COMPATIBILITY.md)

Snapshot: **14 December 2026**. Download from the original author where possible. Forum attachments can be edited in place: filenames alone are not immutable release identifiers.

## Download list

| File | Needed? | Source and purpose |
|---|---|---|
| [`cic_cpl-2026.12.11.zip`](https://spoolstreet.com/attachments/cic_cpl-2026-12-11-zip.117940/) | **Yes** | Full CarPlay installer, scrypt_tokens, edited [post 124](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146049); later [update description](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146091). Latest full public CarPlay package located. |
| `certificate.p7b` + `identity.pk8` in `MFI` | **Yes, for first connection** | Not included in the installer. See [identity requirements](#mfi-identity). An already installed identity can be retained during an update. |
| [`cic_cpl-recovery.zip`](https://spoolstreet.com/attachments/cic_cpl-recovery-zip.117922/) | **Keep before installing** | Author's recovery/uninstaller in [post 116](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146038). **Not an installer or a full backup.** [Use separately](TROUBLESHOOTING.md#uninstall-or-recover). |
| [`CPL.zip`](https://spoolstreet.com/attachments/cpl-zip.117974/) | Only for a matching connection failure | rmrbpt's independent `libcicplay.so` replacement, [post 314](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146261), reporting iPhone 17/iOS 27.2.1 authentication trouble. **Not a new full author release.** |
| [`icons.zip`](https://spoolstreet.com/attachments/icons-zip.118006/) | Optional cosmetic change | Community replacement exit icons, [post 401](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146383). Base installer already contains icons; not required. |
| [`cic_version.zip`](https://spoolstreet.com/attachments/cic_version-zip.117935/) | Maintainer-guided diagnostics only | Author's firmware/DSP extraction utility, [post 137](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146063). Not CarPlay. Keep separate from installation media. |
| [`extract_fs0.zip`](https://spoolstreet.com/attachments/extract_fs0-zip.117954/) | Optional desktop analysis | fs0 extraction script, [post 199](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146136). Not needed on the car. |
| [CIC-Info Windows v0.1.0](https://github.com/snusbandit/cic-info-win/releases/tag/v0.1.0) / [source](https://github.com/snusbandit/cic-info-win) | Optional F-series version check, **before installation** | Windows 64-bit + OBDLink EX; author link in [post 405](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146387). Read-only diagnostic program, **not a coder or E-series tool**. Its readiness mapping does not prove an exact profile exists. [Procedure and limits](TROUBLESHOOTING.md#optional-f-series-windows-version-check). |

The first three ZIPs below were downloaded and inspected as archives, **not executed on a head unit**. Icons and diagnostic archives above were identified from their posts, not independently exercised. No unverified third-party "full package" mirror is required.

## Observed hashes

| Original attachment | Bytes | SHA-256 |
|---|---:|---|
| `cic_cpl-2026.12.11.zip` | 1,167,276 | `b523d03d83beb78c3ea9e88587f913b81bcf06d2a1384bc07acc1c5a9becc098` |
| `cic_cpl-recovery.zip` | 5,687 | `44636f3485909bb0c4f8c24ba1effa81c55c6183b1e911390326068bd373d242` |
| `CPL.zip` | 697,536 | `2d009e8886e2d56ca18ac58c6fb7f0107c770c88fb0f4dbb69380636c48b6cee` |

Machine-readable copy: [SHA256SUMS](../SHA256SUMS). These are **locally observed fingerprints**, not author-signed checksums or a security endorsement. If different, check whether the author replaced the attachment; do not assume the same version string means the same bytes.

PowerShell verification, from the directory containing the downloads:

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath '.\cic_cpl-2026.12.11.zip'
Get-FileHash -Algorithm SHA256 -LiteralPath '.\cic_cpl-recovery.zip'
Get-FileHash -Algorithm SHA256 -LiteralPath '.\CPL.zip'
```

## Exact installer layout

Extract the full installer without renaming or editing its scripts. At the FAT32 stick's root:

```text
USB:\
  copie_scr.sh
  VERSION                         # contains 2026.12.11
  CPL\
    CPPlugin.manifest
    CPPlugin.so
    CPPlugin.xml
    auxsrc
    cicaalive
    dspload
    h264blob.bin
    h264blob_2363004.bin
    install.sh
    libcicplay.so
  CPLSET\
    autostart.off
    drive.txt
    logs.on
    maxfps.txt
    procs.on
    switches.list
    txbatch.on
  ICONS\
    icon_104.png
    icon_156.png
    icon_256.png
  MFI\                            # you supply this directory
    certificate.p7b
    identity.pk8
```

This layout was verified against attachment 117940. Do not place an extra `cic_cpl-2026.12.11` directory above it. `CPLOGS`, `CICINFO` and install reports are **outputs**, not missing download folders. There is no separate required `HMI` folder; late-thread advice saying HMI was corrected to MFI ([posts 422-425](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-22)).

Use a spare, empty FAT32 stick; preserve any existing files before formatting it. Older USB 2.0 sticks sometimes work when newer ones do not; there is **no demonstrated universal capacity limit** ([post 63](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-145907)). Do not mix recovery's root script with the installer's: they have the same filename and opposite purposes.

### MFi identity

The installer explicitly expects `MFI\certificate.p7b` and `MFI\identity.pk8` (PKCS#8 DER private key). Without an existing identity or both supplied files it logs:

```text
WARNING no MFI/ on the stick and none installed: CarPlay will not connect
```

The forum points to [Roylyl/MacPlay](https://github.com/Roylyl/MacPlay), but that project's [provenance notice](https://github.com/Roylyl/MacPlay/blob/main/assets/authentication/SOURCE.txt) says its experimental identity came from DiPlay 0.2.6; redistribution authorization has not been independently confirmed, and its code license does not grant rights to the identity or imply Apple/MFi certification. **Use only identity material you are authorized to use. It is not supplied or mirrored here.** This remains a real prerequisite, not something the installer generates.

Avoid GitHub page "Save as": it can save HTML with the correct-looking extension. Use the actual binary download for an authorized file and check it is not HTML. Users found approximately 164 KB HTML pages where small binary identity files were expected; Explorer's rounded "1 KB" is not a validation method ([post 246](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146189), [post 325](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146277)). Never publish the key, include it in a bug report, or commit it to Git.

### Applying the optional connection patch

Only if the [reported failure matches](TROUBLESHOOTING.md#iphone-will-not-connect): retain the original installer, extract `CPL.zip`, and replace **only** `CPL\libcicplay.so` in a fresh copy of the full USB installer. The patch ZIP contains just that library under `CPL`; it cannot install by itself. Re-run the normal hot-plug installation and inspect the report.

Both original and replacement libraries are 1,280,764 bytes, so file size alone cannot identify the patch. This is a community binary change, not a universal upgrade: another user reports the unpatched base working with iPhone 17/iOS 27.2 ([post 315](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146262)).

## Settings and controls

Verified defaults in the full archive: `drive.txt = 0`, `maxfps.txt = 25`, `autostart.off = 1`, `logs.on = 1`, `procs.on = 1`, `txbatch.on = 1`. Keep them initially. RHD uses `drive.txt = 1`. Optional auto-open can be changed through the CarPlay menu ([author controls update](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146091)).

The installer treats some settings as set-only, others as synchronized switches; a missing file does **not** consistently mean "turn off." In particular, removing `CPLSET\logs.on` does not disable previously enabled logging. Use the menu's logging control and check the reported status. Re-inserting an unchanged installer can restore its supplied settings.

| Control | Reported action in updated package |
|---|---|
| MENU | CarPlay home/widgets, not exit to CIC |
| TEL / NAV / CD-MEDIA | CarPlay phone / navigation / media |
| OPTIONS or exit icon | Return to CIC |
| RADIO | Return to factory radio; not simultaneous background FM in CarPlay |

Sources: [post 160](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146091), [post 224](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146163), [E89 follow-up](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/post-2197664). Controller tilt-to-sidebar support was still unresolved; do not assume every gesture works.

## What installation changes

Static inspection of the author's `CPL\install.sh` and decoded root script shows:

- Flash: plugin under `/mnt/EFS_RO/Hmi/data/ro/Plugins/CPL`; alternate per-user plugin metadata where present.
- HDD: runtime, identity, icons, settings and generated DSP image under `/mnt/hbdebug/cpl`.
- The generated DSP image is built from the car's own image. The original factory DSP image is not overwritten by this script.
- Logs go to `CPLINSTALL.TXT`, `CICINFO.TXT`, `CPLOGS\<n>` and, if found, `CICINFO\HmiMain`.
- A changed installation requests one reboot; an unchanged run reports `UP_TO_DATE_NO_REBOOT`.

**This is not a no-write modification or an all-or-nothing transaction.** A failure can leave earlier changes installed; `CPL_INSTALL_STOPPED` explicitly warns of that. Keep recovery separate and do not infer success from the existence of the menu.
