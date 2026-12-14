# Troubleshooting branches

[Golden path](../README.md) | [Files](DOWNLOADS.md) | [Vehicle reports](COMPATIBILITY.md)

Work on one symptom at a time, while parked. Keep the original ZIP and coding backup. Do not repeatedly flash firmware or apply unrelated coding recipes to diagnose a missing file.

## Coding and a missing CarPlay menu

Back up the **CIC/HU_CIC** coding first. The key reported parameter is **`REMOTE_HMI = aktiv`**. Community checklists also enable `A4A`, `A4A_REMOTE_APPS`, `TERMINAL_UI` and `CONNECTED_DRIVE`, **where present**. These are unit-dependent, not a guarantee that every name exists or every car needs all five. Do not create absent parameters or code another ECU merely to match a screenshot.

| Platform | Reported tool route |
|---|---|
| E-series | NCS Expert + NCS Dummy with a compatible K+DCAN interface; read and save the actual CIC coding before changing it |
| F-series | E-Sys with a compatible ENET setup, or supported BimmerCode/adapter combination; users locate `REMOTE_HMI` under HU_CIC > 3000 HMI in Expert mode |

Evidence: [maintainer on REMOTE_HMI](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-145854), [community coding discussion](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-145902), [F10/BimmerCode success](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146121), [F25 follow-up](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146276), [later checklist](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146359).

After confirming coding, rerun the complete installer and inspect its report. MFi files are necessary for authentication, but their absence is not the same problem as a missing plugin menu.

## Installer does not run or stops

1. Check **FAT32**, extracted root layout, original encoded `copie_scr.sh`, and the **glovebox** port. An installer nested one directory deep is wrong.
2. Remove the stick, let CIC boot fully for 1-2 minutes, then insert it. Do not rely on leaving it connected before startup. Try a known-good older USB 2.0 stick.
3. If there is no `CPLINSTALL.TXT`, the script may never have started, the port/stick may not work, or the stick may not be writable. Check ordinary glovebox USB operation before concluding the CarPlay binary is incompatible.
4. If there is a report, read it completely. `CPL_INSTALL_STOPPED`, `CP_FAIL`, `VERIFY_FAIL`, `CPL_PLUGIN_WRITE_FAILED`, remount failures or "out of space" are **not successful installs**, even if a menu remains. `UP_TO_DATE_NO_REBOOT` can be normal for an unchanged install.
5. Preserve logs. For a known partial installation, consider the [separate author recovery procedure](#uninstall-or-recover) before a clean retry; do not fill flash with alternate packages.

Sources: [hot-plug](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146077), [author follow-up](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146078), [USB-stick example](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-145907), [partial/out-of-space report](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146348), and the [inspected installer](DOWNLOADS.md#what-installation-changes).

## iPhone will not connect

| Symptom | First action |
|---|---|
| `MFI Identity missing` or installer warns no MFI | Supply **both actual binary identity files** in root `MFI`, using an identity you are authorized to use; reinsert full installer after CIC boots. [Identity details](DOWNLOADS.md#mfi-identity). |
| Phone only charges / "no iPhone found" | Use glovebox USB, direct known-good data cable, no hub/dongle. Check phone CarPlay permission. Charging alone does not demonstrate a data link, and this port may provide poor charging. |
| First authentication seems stuck | Give it 1-2 minutes before changing files; the author describes first authentication as slow. |
| `iAP connection ended`, especially the iPhone 17/iOS 27.2.1 case | After checking identity/cable, consider the **optional community library patch**, not an AA ZIP. Preserve the base installer for comparison. [Patch instructions and limits](DOWNLOADS.md#applying-the-optional-connection-patch). |
| Connects then drops with `LINK_LOST` | Try a second proven data cable, collect logs and identify exact head-unit/phone versions. A cable is not a universal fix: the E90 report reproduced across cables. Reboot may restore a wedged audio path, not solve its cause. |

Sources: [author first-auth explanation](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146049), [two-car first connection](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146173), [HTML identity trap](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146277), [library patch](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146261), [E90 LINK_LOST](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146303), [charging limitation](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/post-2197672).

## No picture or noHMI

**Separate authentication from HMI integration.** The phone listing `BMW_CIC`, audio playing, or permission succeeding does not prove the plugin can draw on that HmiMain build.

- Runtime `O:noHMI`, `no HmiMain profile matched`, `HMI executor not captured`, or "Cannot communicate with CIC" warrants collecting the exact build and logs for the developer. Known cases include `B1107-501-1123I` and `B1107-501-1123Q`.
- `HMIMAIN_NOT_FOUND` in **`CICINFO.TXT` alone** is different: the installer's diagnostic attempt to locate/copy the binary can fail. Do not classify support solely from that line.
- `DSP_PATCH_FAILED_UNKNOWN_DSP_IMAGE` or `DSP_BLOB_REJECTED` indicates a DSP-side problem; the installer can proceed without a usable video blob. Send the exact report rather than substituting another car's firmware files.
- Do not rename `MFI` to `HMI`, replace the vehicle's HmiMain with somebody else's, or disable profile checks.

Sources: [F11 build mismatch](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146125), [F25 mismatch](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146388), [E61 noHMI](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146407), [exact E61 build](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146412), and static inspection of `CPL\install.sh`.

**Firmware flashing is not ordinary coding.** If the exact build is unsupported, ask the developer whether a profile can be added, or use a qualified BMW programming specialist. The thread discusses ICOM/MOST and ISTA/P/WinKFP for firmware work; do not extrapolate a casual K+DCAN/ENET flash recipe from the plugin-install instructions ([discussion](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-12)).

## Calls, Siri, echo or muffled music

1. Make a parked test call and check **both directions**. Separately test steering-wheel Siri, guidance and media. Do not assume "Hey Siri" wake support from a successful steering-button test.
2. Compare with BMW Bluetooth disconnected. BMW Bluetooth can take over calls, hiding a broken CP microphone path; disabling it can reveal missing audio. Restore the original state if needed.
3. Inspect vehicle-specific voice/microphone coding. Author advice includes CIC **`SVS = aktiv`** and, with Combox, **`SVS_EIN_AUS = nicht_aktiv`**. This is a diagnostic lead, **not a universal complete coding recipe**. Preserve your original values; `MIC_OVER_MOST`, `MICROPHONE` and `PHONE_TYPE` depend on actual wiring/equipment. A Combox configuration can legitimately show `MICROPHONE = no_microphone`.
4. If the caller hears echo, lower speaker volume as a temporary mitigation. BMW Bluetooth calling can avoid echo on some cars, but one report finds it muffles CarPlay media. There is **no verified universal public echo fix** in the reviewed release.
5. Collect logs for the maintainer. Later E89 call/Siri fixes were tested privately, with public release promised; do not assume `CPL.zip` is that call-audio fix.

Sources: [author coding discussion](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146163), [Combox coding example](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-11), [C16 echo/music comparison](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146297), [E60 echo](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146301), [private fix/development update](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146309), [Z4 follow-up](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/post-2197778).

An existing aftermarket audio retrofit may have changed voice coding/routing. Do not prescribe an FSC bypass, remove unrelated vehicle functions, or blindly overwrite all voice parameters.

## Collecting a useful report

Enable logging in CarPlay, reproduce once, then reinsert the **full installer** USB after boot to collect logs. Save the output on your computer before further attempts:

```text
CPLINSTALL.TXT
CICINFO.TXT
CPLOGS\<n>\...
```

`CPLOGS` uses numbered slots 1-30. It includes system/crash information; the installer moves successfully copied CP runtime logs off the CIC. Once full, archive the numbered directories off the stick and clear those copies before collecting again. Disable logging through the CarPlay menu after diagnosis; removing the stick's `logs.on` file alone does not turn it off.

Include model/year, retrofit status, CIC firmware **and exact build**, audio system/Combox, package filename/hash, whether patched, phone/iOS, cable/port, coding changes, and precise reproduction. State whether other digital audio also stops.

Inspect logs before sharing: they can contain identifiers and vehicle/phone information. Do not post `MFI` keys, whole firmware dumps, or `CICINFO\HmiMain` publicly; share a binary with the maintainer only when requested and legally permitted. The installer tries to copy HmiMain for profile work, so it may be present even if you only intended to collect logs.

Source: the [downloaded installer's](DOWNLOADS.md#what-installation-changes) `cpl_logs` and `cpl_info` functions; [author diagnostic request](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146063).

## Uninstall or recover

This **removes CarPlay**, including its HDD identity/state/settings. Keep your authorized identity securely elsewhere before starting.

1. Use a separate FAT32 stick, or remove the installer payload from the stick you intend to repurpose. Extract **only the recovery ZIP's `copie_scr.sh`** to its root. Do not overwrite your only saved copy of the installer.
2. Fully boot CIC, then insert the recovery stick in the glovebox USB. Maintain stable power and wait for completion/reboot.
3. Read **`CPLRECOVERY.TXT`**. Recovery saves existing CP logs under `CPLRECOVERY\<n>`, attempts to remove the CPL flash/alternate-plugin directories and `/mnt/hbdebug/cpl`, then requests a reboot when changes were made.
4. If it reports `REMOVED_NO_REBOOT_HELPER`, its script instructs holding the volume knob for about **25 seconds** to restart CIC. If it reports a remount/removal failure, stop and retain the report; do not treat it as clean.
5. If retrying, prepare a **fresh full installer** with the correct identity/coding and use the golden path again.

Source: author's [recovery attachment](https://spoolstreet.com/attachments/cic_cpl-recovery-zip.117922/) and its statically decoded script. It does **not** revert coding, restore a complete factory image, or guarantee recovery of a head unit that cannot boot or run USB scripts. A boot loop/unresponsive unit requires specialist recovery, not endless blind USB retries.

## Wireless, radio or AA switching

**Use wired CarPlay first.** See the [wireless status](SOURCES.md#wireless-is-not-the-golden-path); a dongle that works for Android Auto is not CarPlay evidence.

RADIO exits to the factory radio; background FM inside CP was discussed but not implemented ([author](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146163)). Both AA and CP can be installed, but their DSP state can persist: reboot before switching between them; seamless same-boot switching was not established ([author warning](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146042)).
