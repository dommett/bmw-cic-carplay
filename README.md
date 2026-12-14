# Native CarPlay on BMW CIC

**Latest full CarPlay download found: [`cic_cpl-2026.12.11.zip`](https://spoolstreet.com/attachments/cic_cpl-2026-12-11-zip.117940/), by scrypt_tokens ([release post](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146049)).** This is the native, software-only **wired iPhone** solution, not an MMI box or the separate Android Auto project.

Research snapshot: **14 December 2026**; all 22 pages of the main thread through post 429, the complete NBT-look thread through post 16, GitHub, and other BMW forums. [Scope and sources](docs/SOURCES.md).

## Prerequisites - before the USB installer

| Required check | What you need |
|---|---|
| **Identify the CIC and record its version** | CIC **Professional/HIGH**, not Business/MID. Record the ECU software/coding identifiers and exact HmiMain build where available; navigation-map year is not a CIC firmware check. [How to check](docs/TROUBLESHOOTING.md#checking-cic-type-and-version). |
| **Access for OBD-II coding** | E-series: Windows + **K+DCAN + NCS Expert/NCS Dummy**. F-series: Windows + **ENET + E-Sys**, or a vehicle/head-unit-supported **BimmerCode + approved adapter** setup. A generic fault-code reader is not enough. [Choose and prepare the connection](docs/TROUBLESHOOTING.md#obd-ii-equipment-and-preparation). |
| **Back up and enable plugins** | Read/save the original CIC/HU_CIC coding, then verify **`REMOTE_HMI = aktiv`** and the applicable additional settings. The CarPlay USB installer does **not** replace this coding step. [Coding procedure](docs/TROUBLESHOOTING.md#coding-and-a-missing-carplay-menu). |
| **Safe working conditions** | Parked, ignition on/engine off for coding, stable suitable battery support, charged laptop/phone, and no existing communication faults. Firmware flashing is a separate specialist job, not a prerequisite to attempt blindly. |

## Golden path

**Before starting:** experimental third-party software writes to the CIC's flash and HDD. Back up coding, maintain stable vehicle power, and have a recovery plan. Do not start with a unit that already has faults. Perform setup and testing parked.

1. **Check the unit, not just the car.** You need **CIC Professional/HIGH**, a working glovebox USB port, and a supported HmiMain/DSP build. C1A has the strongest evidence, but is not a guarantee. Combox is **not required**. [Reported vehicles](docs/COMPATIBILITY.md) / [firmware mismatch](docs/TROUBLESHOOTING.md#no-picture-or-nohmi).
2. **Confirm OBD-II coding is complete.** Verify **`REMOTE_HMI = aktiv`** in CIC/HU_CIC after backing up and applying the [applicable plugin settings](docs/TROUBLESHOOTING.md#coding-and-a-missing-carplay-menu); available names differ by unit.
3. **Prepare the files.** Download the [author's full installer](https://spoolstreet.com/attachments/cic_cpl-2026-12-11-zip.117940/) and keep the [separate recovery ZIP](https://spoolstreet.com/attachments/cic_cpl-recovery-zip.117922/) on your computer. Extract **installer contents to the root of a FAT32 USB stick**. Add `MFI\certificate.p7b` and `MFI\identity.pk8` from an identity you are authorized to use: **the installer does not include them**. [Exact layout, identity caveat and checksums](docs/DOWNLOADS.md).
4. **Install by hot-plugging.** Let the CIC boot fully, typically 1-2 minutes, **then** insert the stick into the **glovebox** port. Wait for installation and its automatic reboot; do not interrupt power or remove the stick mid-write. Check `CPLINSTALL.TXT` for errors before treating it as successful. A red screen/reboot is reported during installation. [Nothing happens / partial install](docs/TROUBLESHOOTING.md#installer-does-not-run-or-stops).
5. **Connect directly.** Remove the stick. Open **CD/Multimedia > CarPlay > Connect**, then connect the iPhone to that glovebox port with a known-good **data** cable. Accept the phone's CarPlay prompts. Allow **1-2 minutes for first authentication**. The armrest/Combox USB is not the equivalent port. [Connection failures](docs/TROUBLESHOOTING.md#iphone-will-not-connect).
6. **Check the whole experience.** Test maps, music, volume, reverse/PDC return, Siri, and a call in both directions. **Music working does not prove the microphone/call path works.** [Calls, echo and Bluetooth](docs/TROUBLESHOOTING.md#calls-siri-echo-or-muffled-music).
7. **Only then customize.** `CPLSET\drive.txt` containing `1` enables RHD layout; the supplied default is `0`. Leave the supplied 25 FPS default initially. Auto-open is optional; OPTIONS returns to CIC and RADIO returns to radio. [Settings and controls](docs/DOWNLOADS.md#settings-and-controls).

Installation/connection evidence: [author announcement](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146038), [hot-plug advice](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146077), [firsthand two-car procedure](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146173), [updated controls](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146091), and static inspection of the linked installer.

## Pick a branch

| Need | Go to |
|---|---|
| Check CIC version; choose an OBD-II cable/app; back up and code plugins | [Pre-installation checks](docs/TROUBLESHOOTING.md#checking-cic-type-and-version) |
| Download everything required; distinguish official release from patches | [Files, checksums and USB layout](docs/DOWNLOADS.md) |
| Confirmed working models, partial successes and known failures | [Vehicle evidence matrix](docs/COMPATIBILITY.md) |
| Missing menu, missing identity, no picture, disconnects, calls or uninstall | [Troubleshooting](docs/TROUBLESHOOTING.md) |
| Wireless, NBT ID4 appearance, source code, Android Auto or research coverage | [Source audit and project status](docs/SOURCES.md) |
| Major changes since the research baseline, without daily noise | [Tiny updates log](UPDATES.md) |

**Important limits:** no turnkey wireless path was verified; generic dongles fail in several reports. The NBT ID4 skin is a separate, unreleased project, not a prerequisite. Full source for this released CarPlay implementation was **not located**; similarly named GitHub repositories are not a substitute. Binaries, MFi identities and vehicle firmware dumps are not redistributed here.

## Daily maintenance

The repository skill [cic-progress-watch](.github/skills/cic-progress-watch/SKILL.md) checks the source threads and upstream projects, updates these instructions and download fingerprints, and records only major new evidence in `UPDATES.md`. Its [saved coverage](.github/cic-progress-state.json) prevents treating baseline discoveries as new updates. The app's local daily automation invokes it; the computer/app must be available. Quiet runs make no repository commit.

This repository is public. **Do not use it as an MFi backup:** keep an authorized identity in a secure password manager/vault or encrypted backup outside Git. Ignore rules exclude identity files, downloaded binaries and diagnostic dumps, but cannot make a committed secret safe.
