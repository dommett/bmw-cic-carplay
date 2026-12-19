# Prerequisites and troubleshooting

[Golden path](../README.md) | [Files](DOWNLOADS.md) | [Vehicle reports](COMPATIBILITY.md)

Complete the version and OBD-II coding checks **before running the CarPlay installer**. Then use the symptom branches below. Work while parked, keep the original ZIP and coding backup, and do not repeatedly flash firmware or apply unrelated coding recipes to diagnose a missing file.

## Checking CIC type and version

**Required result:** identify CIC Professional/HIGH, save its software identifiers, and compare the actual setup with the [reported builds](COMPATIBILITY.md). A chassis/year, navigation-map version, Bluetooth/media update version or vehicle I-level alone does not establish a matching HmiMain/DSP profile.

| What to record | How to obtain it | What it proves |
|---|---|---|
| Actual head-unit identity | Read the CIC/HU_CIC ECU identification using a compatible BMW diagnostic/coding setup; account for retrofits | Whether the installed unit is the expected CIC, rather than assuming it from the car's build date or screen appearance |
| E-series coding-description/family label, such as `CIC.C1A` | Read **CIC** with NCS Expert and note its detected module/data-file identifier; preserve the original trace. Use compatible BMW diagnostics for the ECU's additional software identification | A useful family/coding-level clue, **not** the exact running HmiMain binary or universal CarPlay approval |
| F-series software IDs | Read the actual HU_CIC software inventory with E-Sys or use the optional tool below; retain raw SWFL/BTLD identifiers/versions and the programming date where reported | More useful evidence than a guessed C1A-equivalent label; an unmapped ID remains unknown |
| Exact HmiMain build, for example `B1107-501-1123I` | Retain it when reported in diagnostics/logs. If ordinary OBD identification does not expose it, ask the maintainer about the [diagnostic-only extraction tools](DOWNLOADS.md#download-list) before installing | The profile distinction that can explain why two nominally C1A cars differ |

Do not install CarPlay merely to discover whether a firmware flash is needed. Compare against the [20 official 12.15 profiles](COMPATIBILITY.md#official-1215-source-profiles). If unsupported or uncertain, obtain a maintainer assessment first; do not copy another unit's firmware or infer support from a green readiness badge. Historical C1A-family [F11](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146125) and [E61](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146412) failures show why exact builds matter: both now have profiles, but the new F11 `1123Q` profile is explicitly not car-tested. New `0947B` has unresolved [missing-menu reports](https://github.com/wdijahah/bmw-cic-mmi/issues/33).

### Optional F-series Windows version check

The thread's [post 405](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146387) links **[CIC-Info Windows](https://github.com/snusbandit/cic-info-win)**. Its [v0.1.0 release](https://github.com/snusbandit/cic-info-win/releases/tag/v0.1.0) provides `CIC-Info-Windows-x64.exe`. The author documents **F-series HU_CIC at ECU address `0x63`, Windows 64-bit, and OBDLink EX USB**; this is **not an E-series checker or a coding tool**.

If you choose to use this third-party program after reviewing its provenance:

1. Follow the [author's quick start](https://github.com/snusbandit/cic-info-win/blob/f7e557f574d99407d9cb36e194564be9a8270210/README.md). Plug OBDLink EX into the driver's OBD-II socket and laptop USB; confirm its COM port in Windows Device Manager. If needed, use the official FTDI driver, not a random driver bundle.
2. With the car parked, turn ignition fully on (**Terminal 15**) and wake CIC. Open the utility yourself; select a **live vehicle scan**, not the offline simulator.
3. Record the actual returned head-unit/software IDs, SVK entries, programming date and any unmapped entries. `NO DATA` is a connection/awake-state failure, not proof of old firmware. The author suggests its software ISO-TP fallback if multi-frame SVK reading fails.
4. Quit the utility before another program uses that adapter.

**Limits:** the author describes its diagnostic requests as read-only UDS `0x22`. Source inspection shows its "ready" classification comes from a local software-ID mapping and sometimes a programming-date heuristic; it does **not** verify the exact installed CarPlay HmiMain profile. Do not follow a suggested firmware-flashing route just because the dashboard recommends one. We inspected documentation/source and release metadata, **not the executable on a vehicle**. [Assessment implementation](https://github.com/snusbandit/cic-info-win/blob/f7e557f574d99407d9cb36e194564be9a8270210/internal/obd/db.go).

## OBD-II equipment and preparation

The **OBD-II socket** is the vehicle diagnostic connector, normally in the driver's footwell. It is not either of the USB ports used later. The cable/adapter and software must be compatible **with each other and with the particular vehicle/head unit**.

| Coding route | Required equipment/software | Important limit |
|---|---|---|
| **E-series desktop** | Windows laptop; suitable **K+DCAN USB** interface/drivers; BMW Standard Tools/EDIABAS with **NCS Expert**, **NCS Dummy**, and matching SP-Daten coding descriptions | NCS Expert communicates with/writes CIC; NCS Dummy interprets/edits its trace. NCS Dummy alone cannot connect to the car. Configure the interface/COM port for EDIABAS and prove a read works before writing. |
| **F-series desktop** | Windows laptop; **ENET OBD-to-Ethernet** cable and Ethernet interface; compatible **E-Sys + PSdZData** for the installed HU_CIC | For this task use reading and targeted **FDL coding**, not TAL/programming or a firmware update. Do not substitute the E-series NCS/K+DCAN recipe. |
| **BimmerCode alternative, only where supported** | App/license needed for coding; an adapter supported for the **exact vehicle, phone/OS and head unit** | Check [supported vehicles](https://bimmercode.app/vehicles/) and [approved adapters](https://bimmercode.app/adapters/) before buying. Model support does not guarantee every retrofitted/unlocked HU_CIC can be accessed or every Expert-mode parameter exists. |

**OBDLink EX above is the version-checker's documented interface, not a blanket recommendation for NCS Expert, E-Sys or BimmerCode.** A generic ELM327 fault-code dongle is not interchangeable with K+DCAN/ENET or proof that coding is supported. Obtain tools/data through authorized sources; no coding suite or proprietary data bundle is redistributed here.

Before any coding: park safely, apply the parking brake, select P where applicable, switch ignition on with engine off, turn unnecessary consumers off, and maintain suitable stable battery support. Keep the laptop/phone powered and prevent sleep. Confirm you can read the correct head unit without communication errors. Save the original identification/coding **outside the app and outside this public repository** before changing it. Never write another car's trace or recode the whole vehicle for this plugin.

Sources: [BimmerCode preparation, connection and backup manual](https://bimmercode.app/manual/), community [NCS Expert overview](https://github.com/bmcodex/bmw-oem-tools-documentation/blob/main/docs/tools/ncs-expert.md), [E-Sys overview](https://github.com/bmcodex/bmw-oem-tools-documentation/blob/main/docs/tools/e-sys.md), and the [thread's F10 coding report](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146121). These are coding/identification routes, not firmware-flashing instructions.

## Coding and a missing CarPlay menu

**This is a prerequisite, not just a remedy for a missing menu.** Back up the **CIC/HU_CIC** coding first. The key reported parameter is **`REMOTE_HMI = aktiv`**. Community checklists also enable `A4A`, `A4A_REMOTE_APPS`, `TERMINAL_UI` and `CONNECTED_DRIVE`, **where present**. These are unit-dependent, not a guarantee that every name exists or every car needs all five. Do not create absent parameters or code another ECU merely to match a screenshot.

| Route | Read, back up, change, then verify |
|---|---|
| **E-series / NCS Expert + NCS Dummy** | Select the correct chassis/profile and **CIC only**. Run the read job (`CODIERDATEN_LESEN` / Read ECU), preserve `FSW_PSW.TRC`, and load that trace with its matching module description in NCS Dummy. Change only the applicable plugin settings, export `FSW_PSW.MAN`, then use a correctly configured manipulation profile and `SG_CODIEREN` for that same CIC. Do not execute a write job during identification. Re-read and compare afterward. |
| **F-series / E-Sys** | Read/save the vehicle order and actual HU_CIC coding data. In its FDL editor change only the applicable plugin parameters; write the edited FDL to **HU_CIC only** and read it back. Do not replace targeted FDL changes with a whole-car/VO coding or TAL flashing procedure. Have an experienced coder handle unfamiliar E-Sys/profile/data setup. |
| **Supported BimmerCode route** | Connect using the app's vehicle/adapter-specific procedure; select **HU_CIC**, let it read/create a backup, and export that backup. In **Expert mode > 3000 HMI**, users locate `REMOTE_HMI`; set it to `aktiv`, check other applicable values, tap **Code**, wait for completion and re-read. If the menu/parameter is absent, stop rather than guessing another ECU. |

Evidence: [maintainer on REMOTE_HMI](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-145854), [community coding discussion](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-145902), [F10/BimmerCode success](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146121), [F25 follow-up](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146276), [later checklist](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146359), [NCS read/write workflow](https://bimerpro.de/en/blogs/bmw-diagnose-software-blog-ista-inpa-esys/ncs-expert-codieren-anleitung-e-serie), and [BimmerCode Expert mode/backups](https://bimmercode.app/manual/). The commercial NCS guide is cited for workflow, not an endorsement of software downloads or its security-setting advice.

BimmerCode warns that Expert mode can cause serious problems and is unsupported by its support team; it also warns that previously unlocked/modified or retrofitted head units may not be accessible. **Do the coding before installing this plugin where possible**; do not casually remove existing retrofits/unlocks to make an app connect. A specialist can confirm the appropriate route.

**Go/no-go:** continue to the USB installer only after recording the head-unit identification, resolving known build incompatibilities, exporting a backup and reading back the required plugin coding. If settings were already enabled, verification/backups are enough; there is no need to write them again. If fixing a missing menu on an existing install, rerun the complete installer after confirming coding and inspect its report. MFi files are necessary for authentication, but their absence is not the same problem as a missing plugin menu.

For current voice/call testing also verify **`SVS = aktiv`** where applicable, leaving `MIC_OVER_MOST` consistent with actual wiring. If voice still fails, use the [symptom-specific `nosvs.on` branch](#calls-siri-echo-or-muffled-music), not wholesale recoding. The AA `feat/codingauto` USB-coding branch was described as **emulator-tested, not vehicle-tested** in the [main-thread discussion](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-26); it does not replace the proven OBD-II prerequisite here.

**12.15 `0947B` missing menu:** [two E90 owners](https://github.com/wdijahah/bmw-cic-mmi/issues/33) report successful patch/copy verification yet no menu after coding/reboot attempts. A mapped plugin file is not proof native-app registration completed; absent `plugin.log` is also inconclusive. Collect fresh post-coding logs for the maintainer instead of repeatedly recoding or assuming an identity fault. No fixed public package was found.

## Installer does not run or stops

1. Check **FAT32**, extracted root layout, original encoded `copie_scr.sh`, and the **glovebox** port. An installer nested one directory deep is wrong.
2. Remove the stick, let CIC boot fully for 1-2 minutes, then insert it. Do not rely on leaving it connected before startup. Try a known-good older USB 2.0 stick.
3. If there is no `CPLINSTALL.TXT`, the script may never have started, the port/stick may not work, or the stick may not be writable. Check ordinary glovebox USB operation before concluding the CarPlay binary is incompatible.
4. If there is a report, read it completely. `CPL_INSTALL_STOPPED`, `CP_FAIL`, `VERIFY_FAIL`, `CPL_PLUGIN_WRITE_FAILED`, remount failures or "out of space" are **not successful installs**, even if a menu remains. `UP_TO_DATE_NO_REBOOT` can be normal for an unchanged install.
5. Preserve logs. For a known partial installation, consider the [separate author recovery procedure](#uninstall-or-recover) before a clean retry; do not fill flash with alternate packages.

Sources: [hot-plug](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146077), [author follow-up](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146078), [USB-stick example](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-145907), [partial/out-of-space report](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146348), and the [inspected installer](DOWNLOADS.md#what-installation-changes).

**Failed 12.14-to-12.15 upgrade:** an [F11/Combox owner](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146635) [confirmed](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146741) recovery/uninstall followed by a fresh full 12.15 install restored connection/video. **Back up the authorized identity first**: recovery removes it along with settings/state. This is a narrow failed-upgrade workaround, not a required step for everyone; [direct overwrite also worked](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146703).

If native USB import, DVD or HDD music already fails, stop and diagnose the stock unit first. The [F02 report](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146914) also has "No information available" under Music Collection > OPTION > Free Memory. That correlation does **not** prove a specific hardware fault, nor does a working free-space display guarantee installation will work.

## iPhone will not connect

| Symptom | First action |
|---|---|
| `MFI Identity missing` or installer warns no MFI | Supply **both actual binary identity files** in root `MFI`, using an identity you are authorized to use; reinsert full installer after CIC boots. [Identity details](DOWNLOADS.md#mfi-identity). |
| Phone only charges / "no iPhone found" | Use glovebox USB, direct known-good data cable, no hub/dongle. Check phone CarPlay permission. Charging alone does not demonstrate a data link, and this port may provide poor charging. |
| First authentication seems stuck | Give it 1-2 minutes before changing files; the author describes first authentication as slow. |
| `iAP connection ended`, especially the iPhone 17/iOS 27.2.1 case | Check identity/cable, then use **official 12.15**, retaining the NTB16 fix. Do not copy the old 12.11 community library over it. [Patch history and limits](DOWNLOADS.md#applying-the-optional-connection-patch). |
| Connects then drops with `LINK_LOST` | Try a second proven data cable, collect logs and identify exact head-unit/phone versions. A cable is not a universal fix: the E90 report reproduced across cables. Reboot may restore a wedged audio path, not solve its cause. |
| 12.14/12.15 repeatedly says `Restarting USB...` then `No iPhone`; port stays dead | Still reported despite automatic recovery. Preserve logs, then restart CIC normally while parked; supported RTL8821CU wireless is an alternative, not a universal fix. See below. |

Sources: [author first-auth explanation](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146049), [two-car first connection](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146173), [HTML identity trap](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146277), [library patch](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146261), [E90 LINK_LOST](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146303), [charging limitation](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/post-2197672).

**Distinguish two USB failures.** A [2013 E92 328i](https://github.com/wdijahah/bmw-cic-mmi/issues/31) timed out before detecting the iPhone despite charging and reading flash drives. [Changing the cable](https://github.com/wdijahah/bmw-cic-mmi/issues/31#issuecomment-7848508207) eventually worked. Try a short, known-good data cable before changing coding. A different [12.15 report on `1123S`](https://github.com/wdijahah/bmw-cic-mmi/issues/25#issuecomment-7837329936) describes a mid-session stall followed by failed USB recovery until CIC reboot.

**12.14 USB reliability:** an [E70 owner](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146584) reproduced hangs across cables, with **8/8 recovery attempts failing until reboot**, and a short successful T2UB Nano wireless test. An [F11 owner](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146561) reports a USB restart/crash after about 20 minutes. These contradict any claim that automatic USB recovery fully resolves disconnects.

**Still present in 12.15:** an [F11 `1123S`/Combox report](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146757) reproduces hangs after 8-22 minutes. [wdijahah/bmw-cic-mmi#25](https://github.com/wdijahah/bmw-cic-mmi/issues/25) documents `io-usb` exiting after recovery gives up, with no replacement started; the original stall's cause remains unresolved. Do not treat proposed recovery code or AI-generated EHCI explanations as a tested released fix.

Another [owner reports wired works with a fully charged phone](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146595) while wireless avoids their issue. Charging the phone before a controlled retest is a narrow workaround lead; the proposed USB-current explanation is **not independently measured or a universal diagnosis**. Do not connect arbitrary powered Y-cables/hubs or backfeed the CIC to test that theory.

## No picture or noHMI

**Separate authentication from HMI integration.** The phone listing `BMW_CIC`, audio playing, or permission succeeding does not prove the plugin can draw on that HmiMain build.

- Runtime `O:noHMI`, `no HmiMain profile matched`, `HMI executor not captured`, or "Cannot communicate with CIC" warrants collecting the exact build and logs. Check official 12.15 first: historical `1123I` and `1123Q` now have profiles, but `1123Q` is not car-tested.
- Historical `HMIMAIN_NOT_FOUND` in **`CICINFO.TXT` alone** is different: the old installer's diagnostic copy attempt could fail. Current 12.15 no longer performs that copy. Do not classify runtime support solely from an old report.
- `DSP_PATCH_FAILED_UNKNOWN_DSP_IMAGE` or `DSP_BLOB_REJECTED` indicates a DSP-side problem; the installer can proceed without a usable video blob. Send the exact report rather than substituting another car's firmware files.
- Do not rename `MFI` to `HMI`, replace the vehicle's HmiMain with somebody else's, or disable profile checks.

Sources: [F11 build mismatch](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146125), [F25 mismatch](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146388), [E61 noHMI](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146407), [exact E61 build](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146412), and static inspection of `CPL\install.sh`.

**China-region `1215A`:** `auxsrc dec2` exit 2/status 512 with video-input failure can be a process-name mismatch (`CicHighAsnSecond`, not the European/US process), even though this HmiMain is listed. **Official 12.15 adds this handling**; [wdijahah/bmw-cic-mmi#6](https://github.com/wdijahah/bmw-cic-mmi/pull/6) closed unmerged because the author implemented it separately. No matching owner's 12.15 retest was found. Report region/build if it persists; do not blindly patch bytes or substitute ECE/US firmware.

**Firmware flashing is not ordinary coding.** If the exact build is unsupported, ask the developer whether a profile can be added, or use a qualified BMW programming specialist. The thread discusses ICOM/MOST and ISTA/P/WinKFP for firmware work; do not extrapolate a casual K+DCAN/ENET flash recipe from the plugin-install instructions ([discussion](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-12)).

### Diagnostic extraction for a missing profile

Only when the maintainer needs exact binaries: use the **separate** [official `cic_cpl-fs0.zip`](DOWNLOADS.md#download-list) on its own FAT32 stick, not mixed with installer/recovery. The [tagged script](https://github.com/wdijahah/bmw-cic-mmi/blob/2026.12.15/cpl/tools/fs0_copie_scr.plain.sh) reads CIC flash, writes `CICVER.TXT`, `CICVER\fs0.img` and related diagnostics to USB, and requests one reboot. It does **not** flash firmware.

Inspect the report for `FS0_COPIED` and a plausible complete dump; `DONE` alone does not establish a successful copy. Save the output privately. On a PC use the tagged source's `cpl/tools/extract_fs0.py` with `CICVER/fs0.img` to extract HmiMain/DSP for a maintainer request. Never publish `fs0.img`, FSC/vehicle identity data or crash dumps; send proprietary binaries only privately when requested and legally permitted.

If the new dumper fails, the **older author `cic_version.zip`** is a reported diagnostic fallback, not an installer substitute: [2011 F25](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146514) and [2011 F11](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146520) owners obtained 128 MiB dumps after the newer tool failed. These are extraction successes, not confirmed CP compatibility.

## Calls, Siri, echo or muffled music

1. Make a parked test call and check **both directions**. Separately test steering-wheel Siri, guidance and media. Do not assume "Hey Siri" wake support from a successful steering-button test.
2. Compare with BMW Bluetooth disconnected. BMW Bluetooth can take over calls, hiding a broken CP microphone path; disabling it can reveal missing audio. Restore the original state if needed.
3. Inspect vehicle-specific voice/microphone coding. Author advice includes CIC **`SVS = aktiv`** and, with Combox, **`SVS_EIN_AUS = nicht_aktiv`**. This is a diagnostic lead, **not a universal complete coding recipe**. Preserve your original values; `MIC_OVER_MOST`, `MICROPHONE` and `PHONE_TYPE` depend on actual wiring/equipment. A Combox configuration can legitimately show `MICROPHONE = no_microphone`.
4. On **12.15**, if call/Siri audio or the mic still fails, create an **empty file named `nosvs.on` in `CPLSET`**, not `nosvs.on.txt`; reinstall with the full stick and inspect the report. This is the author's public workaround for voice connection problems, not a demand to change microphone wiring or a universal echo fix. Reusing an unmodified stick without this synchronized switch can remove it. The workaround [helped a 535d GT owner](https://github.com/wdijahah/bmw-cic-mmi/issues/32#issuecomment-7844625802) but [failed for an E84 owner](https://github.com/wdijahah/bmw-cic-mmi/issues/32#issuecomment-7845497294).
5. If the caller hears echo, lower speaker volume as a temporary mitigation. **12.14 has initial echo/mic support, but faint echo, distant voice and muffled guidance still occur** in the [F11 test](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146532) / [follow-up](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146561). Bluetooth calling avoids echo for some cars but may conflict with/muffle CP audio; a selectable OEM BT media mode is only a [feature request](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146541).
6. Collect normal logs, not call recordings. The old `CPL.zip` connection overlay is **not** the microphone fix and must not replace the 12.15 library.

Sources: [author coding discussion](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146163), [Combox coding example](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-11), [C16 echo/music comparison](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146297), [E60 echo](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146301), [12.14 announcement](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146453), [tagged `nosvs.on` instruction](https://github.com/wdijahah/bmw-cic-mmi/blob/2026.12.15/cpl/README.md#troubleshooting).

**Thin navigation prompts/music muting on 12.15:** [F11 report](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146670) and [logged stream-101 issue](https://github.com/wdijahah/bmw-cic-mmi/issues/30) remain unresolved. The release's shorter duck-release timing is not proof of a cure. Wireless dropout fixes below address different media-transport/clock problems, not every voice symptom.

An existing aftermarket audio retrofit may have changed voice coding/routing. Do not prescribe an FSC bypass, remove unrelated vehicle functions, or blindly overwrite all voice parameters.

## Collecting a useful report

**Log collection reruns the installer.** [Pulling the stick early](https://github.com/wdijahah/bmw-cic-mmi/pull/28) can remove files from the CIC. Use the same complete media and wait for processing and any reboot to finish.

Enable logging in CarPlay, reproduce once, then reinsert the **full installer** USB after boot to collect logs. Save the output on your computer before further attempts:

```text
CPLINSTALL.TXT
CICINFO.TXT
CPLOGS\<n>\...
```

`CPLOGS` uses numbered slots 1-30. It includes system/crash information; the installer moves successfully copied CP runtime logs off the CIC. Once full, archive the numbered directories off the stick and clear those copies before collecting again. Disable logging through the CarPlay menu after diagnosis; removing the stick's `logs.on` file alone does not turn it off.

Include model/year, retrofit status, CIC firmware **and exact build**, audio system/Combox, package filename/hash, whether patched, phone/iOS, cable/port, coding changes, and precise reproduction. State whether other digital audio also stops.

Inspect logs before sharing: they can contain identifiers, vehicle/phone information and crash dumps. **Never casually enable `aecrec.on` or `aecrec.all`: those switches record both sides of calls.** Do not include recordings without the necessary consent/legal authorization. Do not post `MFI` keys, whole firmware dumps or old `CICINFO\HmiMain` outputs publicly; share binaries with the maintainer only when requested and legally permitted. Current 12.15 does not copy HmiMain in `cpl_info`, but old logs/media may still contain it.

Source: the [downloaded installer's](DOWNLOADS.md#what-installation-changes) `cpl_logs` and `cpl_info` functions; [author diagnostic request](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146063).

## Uninstall or recover

This **removes CarPlay**, including its HDD identity/state/settings. Keep your authorized identity securely elsewhere before starting.

1. Use a separate FAT32 stick, or remove the installer payload from the stick you intend to repurpose. Extract **only the recovery ZIP's `copie_scr.sh`** to its root. Do not overwrite your only saved copy of the installer.
2. Fully boot CIC, then insert the recovery stick in the glovebox USB. Maintain stable power and wait for completion/reboot.
3. Read **`CPLRECOVERY.TXT`**. Recovery saves existing CP logs under `CPLRECOVERY\<n>`, attempts to remove the CPL flash/alternate-plugin directories and `/mnt/hbdebug/cpl`, then requests a reboot when changes were made.
4. If it reports `REMOVED_NO_REBOOT_HELPER`, its script instructs holding the volume knob for about **25 seconds** to restart CIC. If it reports a remount/removal failure, stop and retain the report; do not treat it as clean.
5. If retrying, prepare a **fresh full installer** with the correct identity/coding and use the golden path again.

Source: author's [12.15 recovery asset](https://github.com/wdijahah/bmw-cic-mmi/releases/download/2026.12.15/cic_cpl-recovery.zip) and [tagged recovery source](https://github.com/wdijahah/bmw-cic-mmi/blob/2026.12.15/cpl/installer/recovery_copie_scr.plain.sh). It does **not** revert coding, restore a complete factory image, or guarantee recovery of a head unit that cannot boot or run USB scripts. A boot loop/unresponsive unit requires specialist recovery, not endless blind USB retries.

## Wireless, radio or AA switching

**Use wired CarPlay first.** See the [wireless status](SOURCES.md#wireless-is-not-the-golden-path); a dongle that works for Android Auto is not CarPlay evidence.

RADIO exits to the factory radio; background FM inside CP was discussed but not implemented ([author](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146163)). Both AA and CP can be installed, but their DSP state can persist: reboot before switching between them; seamless same-boot switching was not established ([author warning](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146042)).

For F11 `1123B` camera/PDC return or roller/track problems, **12.15 now includes** [wdijahah/bmw-cic-mmi#5](https://github.com/wdijahah/bmw-cic-mmi/pull/5). Wheel-direction inversion [wdijahah/bmw-cic-mmi#13](https://github.com/wdijahah/bmw-cic-mmi/pull/13) is later source only. AA/CP coexistence [wdijahah/bmw-cic-mmi#7](https://github.com/wdijahah/bmw-cic-mmi/pull/7) is merged later, **not in 12.15 and not car-tested**; keep the reboot precaution.

**Wireless music clicks/dropouts:** E89 testing accompanies merged [retransmission fixes](https://github.com/wdijahah/bmw-cic-mmi/pull/10) and [DSP-clock resampling](https://github.com/wdijahah/bmw-cic-mmi/pull/15), but **neither is in the published 12.15 ZIP**. Tests used contributor binary patches, not a reproduced QNX source build; the resampling report includes only a short listening test. Do not copy an unidentified loose library or present this as a stable new release.
