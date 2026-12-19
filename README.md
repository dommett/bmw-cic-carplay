# Native CarPlay on BMW CIC

**Latest full CarPlay download found: [`cic_cpl-2026.12.15.zip`](https://github.com/wdijahah/bmw-cic-mmi/releases/download/2026.12.15/cic_cpl-2026.12.15.zip), by scrypt_tokens ([release/source](https://github.com/wdijahah/bmw-cic-mmi/releases/tag/2026.12.15)).** Published 16 December: 20 HmiMain profiles, button remapping/F-series wheel support, Asia-process fix and experimental AirPlay mirroring. Not an MMI box or the separate Android Auto project.

Research snapshot: **18 December 2026**; main thread through page 32/post 638, NBT-look through page 2/post 31, Z4 through page 3/post 57, plus GitHub/forum searches. **12.15 USB hangs and wireless audio dropouts remain reported; later source fixes are not in the ZIP.** [Major updates](UPDATES.md) / [scope and sources](docs/SOURCES.md).

This repo is an installation guide. The [upstream project](https://github.com/wdijahah/bmw-cic-mmi/tree/2026.12.15/cpl) provides the software. **2013 E92 M3 owners can start with [two checks that need no diagnostic tools](docs/COMPATIBILITY.md#2013-e92-m3).**

## Prerequisites - before the USB installer

| Required check | What you need |
|---|---|
| **Identify the CIC and record its version** | CIC **Professional/HIGH**, not Business/MID. Record the ECU software/coding identifiers and exact HmiMain build where available; navigation-map year is not a CIC firmware check. [How to check](docs/TROUBLESHOOTING.md#checking-cic-type-and-version). |
| **Confirm access to an authorized [MFi identity](docs/DOWNLOADS.md#mfi-identity)** | The installer omits the certificate and private key. Without them a fresh installation cannot connect. Resolve this before buying equipment or changing the car. |
| **Access for OBD-II coding** | E-series: Windows + **K+DCAN + NCS Expert/NCS Dummy**. F-series: Windows + **ENET + E-Sys**, or a vehicle/head-unit-supported **BimmerCode + approved adapter** setup. A generic fault-code reader is not enough. [Choose and prepare the connection](docs/TROUBLESHOOTING.md#obd-ii-equipment-and-preparation). |
| **Back up and enable plugins** | Read/save the original CIC/HU_CIC coding, then verify **`REMOTE_HMI = aktiv`** and the applicable additional settings. The CarPlay USB installer does **not** replace this coding step. [Coding procedure](docs/TROUBLESHOOTING.md#coding-and-a-missing-carplay-menu). |
| **Safe working conditions** | Parked, ignition on/engine off for coding, stable suitable battery support, charged laptop/phone, and no existing communication faults. Firmware flashing is a separate specialist job, not a prerequisite to attempt blindly. |

## Golden path

**Before starting:** experimental third-party software writes to the CIC's flash and HDD. Back up coding, maintain stable vehicle power, and have a recovery plan. The [uninstaller](docs/TROUBLESHOOTING.md#uninstall-or-recover) cannot restore coding or rescue a unit that cannot boot or run USB scripts. Do not start with a unit that already has faults. Perform setup and testing parked.

1. **Check the unit, not just the car.** You need **CIC Professional/HIGH**, a working glovebox USB port, and a supported HmiMain/DSP build. C1A has the strongest evidence, but is not a guarantee. Combox is **not required**. [Reported vehicles](docs/COMPATIBILITY.md) / [firmware mismatch](docs/TROUBLESHOOTING.md#no-picture-or-nohmi).
2. **Confirm OBD-II coding is complete.** Verify **`REMOTE_HMI = aktiv`** in CIC/HU_CIC after backing up and applying the [applicable plugin settings](docs/TROUBLESHOOTING.md#coding-and-a-missing-carplay-menu); available names differ by unit.
3. **Prepare the files.** Download the [author's full installer](https://github.com/wdijahah/bmw-cic-mmi/releases/download/2026.12.15/cic_cpl-2026.12.15.zip) and keep its [separate recovery ZIP](https://github.com/wdijahah/bmw-cic-mmi/releases/download/2026.12.15/cic_cpl-recovery.zip) on your computer. Verify both ZIPs before extraction. Keep recovery on separate media. Extract **installer contents to the root of a FAT32 USB stick**. Add `MFI\certificate.p7b` and `MFI\identity.pk8` from an identity you are authorized to use: **the installer does not include them**. [Layout and checksums](docs/DOWNLOADS.md).
4. **Install by hot-plugging.** Let the CIC boot fully, typically 1-2 minutes, **then** insert the stick into the **glovebox** port. Wait for installation and its automatic reboot. Keep power stable and leave the stick connected until processing finishes, [even during log collection](https://github.com/wdijahah/bmw-cic-mmi/pull/28). After completion, remove the stick and read `CPLINSTALL.TXT` on your computer. A red screen or a reboot alone cannot confirm success. [Nothing happens / partial install](docs/TROUBLESHOOTING.md#installer-does-not-run-or-stops).
5. **Connect directly.** After a clean report, open **CD/Multimedia > CarPlay > Connect**, then connect the iPhone to that glovebox port with a known-good **data** cable. Accept the phone's CarPlay prompts. Allow **1-2 minutes for first authentication**. The armrest/Combox USB is not the equivalent port. [Connection failures](docs/TROUBLESHOOTING.md#iphone-will-not-connect).
6. **Check the whole experience.** Test maps, music, volume, reverse/PDC return, Siri, and a call in both directions. **Music working does not prove the microphone/call path works.** [Calls, echo and Bluetooth](docs/TROUBLESHOOTING.md#calls-siri-echo-or-muffled-music).
7. **Only then customize.** `CPLSET\drive.txt = 1` enables RHD; default is `0`. Leave 25 FPS initially. OPTIONS returns to CIC, RADIO to radio; `buttons.txt` remaps controls. [Settings](docs/DOWNLOADS.md#settings-and-controls) / [optional wireless mirroring](docs/SOURCES.md#experimental-airplay-mirroring).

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

**Optional wireless:** [RTL8821CU / TP-Link T2UB Nano or Raspberry Pi Zero 2 W](docs/SOURCES.md#wireless-is-not-the-golden-path); use wired first to isolate installation faults. These are not generic Carlinkit-style adapters. The NBT ID4 skin remains separate and unreleased. [CarPlay source is now public](docs/SOURCES.md#source-code-found); binaries, MFi identities and vehicle firmware dumps are not redistributed here.

## Daily maintenance

The repository skill [cic-progress-watch](.github/skills/cic-progress-watch/SKILL.md) defines the research/update procedure; [saved coverage](.github/cic-progress-state.json) prevents repeat announcements. **A skill does not schedule itself:** the earlier local automation was only a review draft, not a saved daily job. No scheduled execution was verified; this update was run manually. A daily automation still needs to be saved and enabled on its intended execution host. Quiet checks make no repository commit.

This repository is public. **Do not use it as an MFi backup:** keep an authorized identity in a secure password manager/vault or encrypted backup outside Git. Ignore rules exclude identity files, downloaded binaries and diagnostic dumps, but cannot make a committed secret safe.
