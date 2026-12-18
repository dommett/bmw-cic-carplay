# Source audit and release status

[Golden path](../README.md) | [Files](DOWNLOADS.md) | [Vehicle reports](COMPATIBILITY.md) | [Troubleshooting](TROUBLESHOOTING.md)

## What was reviewed

Research snapshot: **18 December 2026**. Previous coverage reached main-thread page 26/post 519; this check revisited the cursor/preceding-page overlap and continued through **page 32/post 638**, plus all five older edited author/patch posts required by the monitoring skill. NBT-look now reaches **page 2/post 31**, Z4 **page 3/post 57**. Read browser-visible text, including corrections and useful quotes; videos/images were not exhaustively transcribed. No software was executed or tested on a vehicle for this repository. Post numbers can change; linked post IDs are the stable references.

All main-thread pages reviewed:

[1](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/) /
[2](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-2) /
[3](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-3) /
[4](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-4) /
[5](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-5) /
[6](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-6) /
[7](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-7) /
[8](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-8) /
[9](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-9) /
[10](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-10) /
[11](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-11) /
[12](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-12) /
[13](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-13) /
[14](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-14) /
[15](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-15) /
[16](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-16) /
[17](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-17) /
[18](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-18) /
[19](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-19) /
[20](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-20) /
[21](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-21) /
[22](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-22) /
[23](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-23) /
[24](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-24) /
[25](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-25) /
[26](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-26) /
[27](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-27) /
[28](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-28) /
[29](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-29) /
[30](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-30) /
[31](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-31) /
[32](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-32).

Additional primary discussion: [NBT ID4 look for CIC](https://spoolstreet.com/threads/nbt-id4-look-for-cic.11729/) / [page 2](https://spoolstreet.com/threads/nbt-id4-look-for-cic.11729/page-2), through [post 31](https://spoolstreet.com/threads/nbt-id4-look-for-cic.11729/post-146868). The [linked CP installation guide](https://spoolstreet.com/threads/apple-carplay-running-on-cic-native.11739/post-146431), inspected in the previous check, withdrew its all-in-one overlay because that replaced the F30 `1123S` profile.

Cross-check: Z4-forum [page 1](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/), [page 2](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/page-2) and [page 3](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/page-3), now through [post 57](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/post-2198184). New replies add no substantive test result. The earlier [12.14 E89 update](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/post-2198112) reports strong performance but explicitly says wireless/AEC were not tested; [post 52](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/post-2198116) confirms steering-wheel Siri and no simultaneous radio/CP yet. This is the same Spoolstreet participant cross-posting, not independent vehicle validation.

Bimmerpost/E90Post and Bimmerfest searches did not locate a newer native CIC package. The relevant-looking [F10 Bimmerpost discussion](https://f10.bimmerpost.com/forums/showthread/1856670/apple-carplay-module-for-2011-cic) and [Bimmerfest retrofit thread](https://www.bimmerfest.com/threads/carplay-android-retrofit-for-cic-idrive-bimmertech-version-and-it%E2%80%99s-amazing.1391271/) describe hardware modules, not this solution. A [car1337 result](https://car1337.com/threads/cic-android-auto.1547/) was inaccessible (HTTP 403) and was not used as evidence. Search results are not proof that no other release exists.

## Release hierarchy: do not mix the projects

| Project/artifact | Status at snapshot | Decision |
|---|---|---|
| **scrypt_tokens `cic_cpl-2026.12.15.zip`** | Official full CP release, published 16 December 20:46 UTC; 20 profiles, experimental mirroring, button remapping/F-series wheel support, Asia-process and voice/audio changes | Current base. [Author](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146625), [release](https://github.com/wdijahah/bmw-cic-mmi/releases/tag/2026.12.15). USB hangs, wireless dropouts and some voice problems remain reported. |
| **rmrbpt `CPL.zip` / old 12.11 base** | Historical connection workaround | NTB16 fix included since 12.14; do not overlay the old library on 12.15. [Original report](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146261), [merged source fix](https://github.com/wdijahah/bmw-cic-mmi/pull/4). |
| Camera/PDC/roller and China-process handling | **Now in 12.15** | F11 `1123B` [wdijahah/bmw-cic-mmi#5](https://github.com/wdijahah/bmw-cic-mmi/pull/5) is included. `CicHighAsnSecond` handling was implemented independently; [wdijahah/bmw-cic-mmi#6](https://github.com/wdijahah/bmw-cic-mmi/pull/6) closed unmerged. China-owner 12.15 retest not found. |
| Wireless retransmission and DSP-clock resampling fixes | Merged 17/18 December, **after 12.15** | [wdijahah/bmw-cic-mmi#10](https://github.com/wdijahah/bmw-cic-mmi/pull/10) and [wdijahah/bmw-cic-mmi#15](https://github.com/wdijahah/bmw-cic-mmi/pull/15): E89 contributor-patched binaries tested; source not QNX-built by contributor. Not a new official ZIP. |
| AA/CP coexistence, wheel inversion, installer/localization changes | Merged later source, **not 12.15** | [wdijahah/bmw-cic-mmi#7](https://github.com/wdijahah/bmw-cic-mmi/pull/7) (CarPlay-side, not car-tested), [wdijahah/bmw-cic-mmi#13](https://github.com/wdijahah/bmw-cic-mmi/pull/13), [wdijahah/bmw-cic-mmi#11](https://github.com/wdijahah/bmw-cic-mmi/pull/11). Universal-stick [wdijahah/bmw-cic-mmi#8](https://github.com/wdijahah/bmw-cic-mmi/pull/8) closed unmerged; no official universal release. |
| josemalm32 Android Auto 1.1.2 | Separate released Android-phone implementation | Not an iPhone/CarPlay installer. [upstream release](https://github.com/josemalm32/bmw-cic-androidauto/releases/tag/1.1.2). |
| Early pvalerio AA CustomV3 packages | Superseded by upstream AA changes | Do not prefer old custom packages over upstream. [edited post 21](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-145800). |
| Third-party "full package" mirrors | Ambiguous provenance/version, sometimes conflated with AA in replies | Not used as canonical downloads. See [confusion in posts 331-336](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-17). |

For refreshing this guide, check the **edited author post and attachment bytes**, then later author replies. A later comment date or ZIP timestamp is not necessarily a later complete release.

## Source code found

**The author's actual CarPlay source is public: [wdijahah/bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi), under `cpl/`.** The edited release posts and [12.15 announcement](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146625) establish provenance. The old `wdijahah/bmw-cic-androidauto` URL redirects there; it is not the separate josemalm32 repository.

Release **2026.12.15** points to commit [`bf880fd926c328507379042ba7a5ab30bf8dcb13`](https://github.com/wdijahah/bmw-cic-mmi/tree/bf880fd926c328507379042ba7a5ab30bf8dcb13). Use that revision when comparing release behavior, not development `main`. NTB16 [wdijahah/bmw-cic-mmi#4](https://github.com/wdijahah/bmw-cic-mmi/pull/4), F11 [wdijahah/bmw-cic-mmi#5](https://github.com/wdijahah/bmw-cic-mmi/pull/5) and AAC-ELD [wdijahah/bmw-cic-mmi#3](https://github.com/wdijahah/bmw-cic-mmi/pull/3) are included; the later fixes above are not. Last observed development head: [`8fbff78ea982700728a9e4b75348b2c58c40b336`](https://github.com/wdijahah/bmw-cic-mmi/commit/8fbff78ea982700728a9e4b75348b2c58c40b336).

The [tagged build guide](https://github.com/wdijahah/bmw-cic-mmi/blob/2026.12.15/cpl/README.md) specifies recursive submodules; appropriately licensed **QNX Momentics 6.3.0 SP3 SH4 GNU tools**, **TI C6000 7.4.24**, Python 3.9+ and Pillow. Build with `cpl/tools/build.py`, setting `QNX_HOST`, `QNX_TARGET`, `TI_CGT`, `DSP_BUILD`, `ICONS_DIR` and, only for an authorized identity outside Git, `MFI_DIR`. Without `MFI_DIR`, the built stick omits the identity. Toolchain access and code licensing do not grant rights to MFi material.

`cpl` is GPL-3.0 **except `cpl/src/dsp`**, which retains PolyForm Noncommercial 1.0.0 terms; shared/third-party components have their own notices. `aa/` is separate. Installer/recovery source and downloaded archive settings were inspected; we did not reproduce the build or audit the entire source/binaries.

| Public source | What it actually provides |
|---|---|
| [wdijahah/bmw-cic-mmi/cpl](https://github.com/wdijahah/bmw-cic-mmi/tree/2026.12.15/cpl) | Author's actual native **CarPlay** plugin/runtime, installer, DSP changes, wireless implementation and build tooling; [shared components](https://github.com/wdijahah/bmw-cic-mmi/tree/2026.12.15/com) include decoder and Realtek firmware. |
| [josemalm32/bmw-cic-androidauto](https://github.com/josemalm32/bmw-cic-androidauto) | Real CIC **Android Auto** plugin/DSP/installer/build source. PolyForm Noncommercial license; preserve upstream terms/notices. |
| [gpawlowicz/bmw-cic-carplay](https://github.com/gpawlowicz/bmw-cic-carplay) | Fork with experimental `feature/carplay-cic-native` and `feature/carplay-ccpa` branches; no verified matching release. **Not the source of scrypt_tokens' working binary.** |
| [AirisRX/bmw-cic-carplay](https://github.com/AirisRX/bmw-cic-carplay) | Previously diagnostics/planning, not the released receiver; returned 404 during this check. Do not rely on its older feasibility conclusions. |
| [pvalerio's cicbridge attachment](https://spoolstreet.com/attachments/wireless-carplay-pi-zip.118066/) | Python bridge/receiver scripts plus setup/README and experimental mirroring libraries; source is attached to the [original forum post](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146205), not a verified standalone GitHub project. |
| [Roylyl/MacPlay](https://github.com/Roylyl/MacPlay) | macOS CarPlay receiver source, not a CIC plugin; identity rights are separate from code licensing. [Provenance caveat](DOWNLOADS.md#mfi-identity). |
| [snusbandit/cic-info-win](https://github.com/snusbandit/cic-info-win) | Diagnostic/readiness source; not a CarPlay implementation. |
| [josemalm32/cic-plugin-framework](https://github.com/josemalm32/cic-plugin-framework) | Separate early CIC framework. Its [author's WIP post](https://spoolstreet.com/threads/wip-cfw-%E2%80%93-a-small-plugin-framework-for-cic.11732/post-146304) describes emulator/host tests and unresolved in-car rendering. Not a CP prerequisite. |

### Android Auto, only if you also need it

Latest stable upstream release located: **1.1.2**, published 2 December 2026, [release notes](https://github.com/josemalm32/bmw-cic-androidauto/releases/tag/1.1.2), [AAPlugin-1.1.2-usb.zip](https://github.com/josemalm32/bmw-cic-androidauto/releases/download/1.1.2/AAPlugin-1.1.2-usb.zip). The maintainer now links **1.1.3-test2** in [post 599](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146799); a [C13 retest works](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146921). That is a test package, **not stable AA or a CarPlay release**; it was not downloaded/hashed here.

Observed archive: **262,688 bytes**, SHA-256 `a313910725e2f279836c92a078ebedb55bd27a686c1a494a8ebc86f9ba64c9bc`. Its certificate filenames are `AAHU.CRT`/`AAHU.KEY`, **not** CarPlay's MFi filenames. Keep the installer media distinct. The AA ZIP was inspected without executing it.

For source builds follow upstream [build instructions](https://github.com/josemalm32/bmw-cic-androidauto#readme): recursive checkout, appropriately licensed QNX Momentics 6.3.x SH toolchain, Python 3.8+, and `python tools\build.py`. Do not assume this builds the forum CarPlay binary. Development `main` contains changes beyond 1.1.2, including an uninstaller; an unreleased commit is not a new tagged release.

## Wireless is not the golden path

**Verify wired installation first**, then choose one of these public, still experimental routes. Factory Combox alone does not provide the required Wi-Fi receiver.

### Direct RTL8821CU

Official **12.15** retains the driver/firmware introduced in 12.14. The [tagged author guide](https://github.com/wdijahah/bmw-cic-mmi/blob/2026.12.15/cpl/README.md#wireless) names **TP-Link Archer T2UB Nano (RTL8821CU Wi-Fi + Bluetooth)** as tested. Other RTL8821CU combo devices are untested; **RTL8811CU, RTL8812BU and RTL8188 are unsupported**. Verify the actual chipset, not just a similar product name.

After installing the full release, replace the phone cable with that dongle in the glovebox port, open CarPlay/Connect, wait for **"Waiting for iPhone"**, then select the car in iPhone **Settings > General > CarPlay**, allowing Bluetooth/Wi-Fi prompts ([pairing report](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146884)). The author's guide does not document a separate manual SSID/password setup. An [E70 short test](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146584) avoids its wired hangs; an [F07 CIC HIGH/T2UB report](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146610) works but Spotify cuts out. The F07 owner's custom tweaks are unspecified.

**12.15 is not dropout-free.** [wdijahah/bmw-cic-mmi#10](https://github.com/wdijahah/bmw-cic-mmi/pull/10) reports E89/T2UB packet loss and a tested retransmission binary patch; [wdijahah/bmw-cic-mmi#15](https://github.com/wdijahah/bmw-cic-mmi/pull/15) adds resampling for measured DSP clock drift, with a seven-minute contributor-patched listening test. Both merged **after** 12.15; source was not QNX-built by that contributor. Short patched-binary tests do not certify every phone/dongle or supply a new official release.

Generic Carlinkit-style CP adapters remain a different protocol/device class, not interchangeable with the supported Wi-Fi/BT stick. The [E87 report](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146385) has wired CP but failed generic adapters. SAVIO TR-19 reports concern **Android Auto**, not this CarPlay path.

### Experimental AirPlay mirroring

**Official 12.15 adds screen mirroring**, separate from normal CarPlay. Keep the supported RTL8821CU Wi-Fi/BT dongle connected; mirroring **does not use the phone cable**. With `CPLSET\mirror.on` present (shipped default), use iPhone **Control Center > Screen Mirroring** on the dongle's Wi-Fi. The tagged guide describes AAC-ELD media audio, portrait rotated 90 degrees/centered, and returning to CP afterward. Remove `mirror.on` from the installer and reinstall to disable. [Author's instructions](https://github.com/wdijahah/bmw-cic-mmi/blob/2026.12.15/cpl/README.md), [firsthand success with noticeable A/V delay](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146704). Test video **only while safely parked**; this is experimental, not a low-latency guarantee.

### Raspberry Pi Zero 2 W alternative

pvalerio now supplies [Wireless-CarPlay-Pi.zip](https://spoolstreet.com/attachments/wireless-carplay-pi-zip.118066/) in the [updated original post](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146205). Its README names **Z4 E89** testing. The [later update](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146495) adds Siri/mic audio against 12.14. This is a more involved community bridge, not an official ready-flashed image.

1. Establish working wired CP; obtain **Pi Zero 2 W**, short micro-USB **data** cable and a spare microSD. Use **8 GB+** per the archive README (the forum post says 2 GB+).
2. Flash the official [DietPi Raspberry Pi 64-bit image](https://dietpi.com/#download), Debian 13; enable Wi-Fi/country in `dietpi.txt` and configure home Wi-Fi in `dietpi-wifi.txt`, following [DietPi's preparation guide](https://dietpi.com/docs/install/). Formatting erases that SD card.
3. Copy only `cicbridge` to the boot partition. Add your authorized identity privately under `cicbridge/MFI`; none is included. Do **not** copy the ZIP's loose `libcicplay.so` into the CIC installer for ordinary wireless CP.
4. First boot on a separate power supply, finish DietPi's own first-run/SSH setup and change its default password. Review the script before running **`bash /boot/firmware/cicbridge/setup.sh` on the Pi**. It installs packages, changes boot/network/service settings and reboots into a read-only-root configuration; it is not a script to run on the car or your PC.
5. Connect the Pi's middle **USB data** port, not PWR, to glovebox USB; wait about a minute. Select CIC CarPlay > Connect; on iPhone select **CIC CarPlay** in Settings > General > CarPlay and confirm pairing/CarPlay.
6. For diagnosis use the archive's `cblog`/`cbsave` instructions. For an update, `cbrw` reboots writable; replace the scripts and rerun setup to restore read-only mode. Read-only root reduces power-cut risk, not an absolute guarantee against corruption; pairing/boot data can still be written.

Keep the SD card, Wi-Fi configuration and identity private. The archive's optional `cicmirror` plus loose **12.14-only** `libcicplay.so` is a historical experimental landscape-mirroring branch, not part of official 12.14. **Do not copy that old library over 12.15**, which has its own mirroring implementation; the Pi bridge's 12.15 interoperability was not independently retested here. Only test video while safely parked.

## Cluster displays are unreleased experiments

[Track-list demo](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146735) / [wdijahah/bmw-cic-mmi#29](https://github.com/wdijahah/bmw-cic-mmi/pull/29) and [navigation demo](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146731) / [wdijahah/bmw-cic-mmi#36](https://github.com/wdijahah/bmw-cic-mmi/pull/36) are **open PRs, not 12.15 features**. Turn-arrow work-branch testing used an F11 `1123B`, standard non-6WA cluster, wired iPhone 16 Pro Max/iOS 27.2.1 and Apple Maps. The submitted branch/new arrow artwork was not fully car-tested; other builds/clusters, wireless, other apps and HUD are not established. Do not add these switches expecting released support.

## NBT ID4 appearance is separate and unreleased

BoostMakers' [announcement](https://spoolstreet.com/threads/nbt-id4-look-for-cic.11729/post-146283) reports an HMI skin/animation modification tested on their **E90 C1A**. It is not a replacement NBT head unit, a CarPlay release, or required for native CP.

[Post 7](https://spoolstreet.com/threads/nbt-id4-look-for-cic.11729/post-146292) says distribution is planned but each HMI version needs adaptation; plugin activation is required. [Post 13](https://spoolstreet.com/threads/nbt-id4-look-for-cic.11729/post-146335) explains the working name "Sport," switchable factory/ID4 appearance, animation choices and a custom drawing engine; switching appearance does not require reboot.

Through **page 2/post 31**, the thread still contains **no public installer/source download**; the author's ["Not yet"](https://spoolstreet.com/threads/nbt-id4-look-for-cic.11729/post-146516) remains the latest release answer. The new [CP/AA coexistence question](https://spoolstreet.com/threads/nbt-id4-look-for-cic.11729/post-146844) is unanswered, not compatibility confirmation. Do not install unrelated "ID4" firmware or wait for this skin to install CarPlay.

## Evidence limits and redistribution

Vehicle claims are first-person reports with qualifications, not a manufacturer support list. Exact phone/firmware strings are reported as written. No long-term thermal, battery-drain or reliability assessment was established. A good short test is not a longevity guarantee.

Only documentation and observed checksums are stored here. Author binaries are linked, not mirrored; no MFi identity/private key, firmware image or third-party source tree is bundled. Downloads were statically inspected; none was run against a vehicle. This preserves provenance without implying redistribution permission, endorsement, or a complete source-code audit.

### Prerequisite documentation cross-check

The version/coding prerequisites additionally use the [BimmerCode manual](https://bimmercode.app/manual/), [vehicle support](https://bimmercode.app/vehicles/), [adapter matrix](https://bimmercode.app/adapters/), community [NCS Expert](https://github.com/bmcodex/bmw-oem-tools-documentation/blob/main/docs/tools/ncs-expert.md) / [E-Sys](https://github.com/bmcodex/bmw-oem-tools-documentation/blob/main/docs/tools/e-sys.md) overviews and a [detailed NCS workflow](https://bimerpro.de/en/blogs/bmw-diagnose-software-blog-ista-inpa-esys/ncs-expert-codieren-anleitung-e-serie). These establish tool/connection workflows, not universal head-unit compatibility or permission to redistribute coding software.

[CIC-Info Windows v0.1.0](https://github.com/snusbandit/cic-info-win/releases/tag/v0.1.0), published 14 December 2026, has an executable asset. Its [quick start](https://github.com/snusbandit/cic-info-win/blob/f7e557f574d99407d9cb36e194564be9a8270210/README.md) and [assessment source](https://github.com/snusbandit/cic-info-win/blob/f7e557f574d99407d9cb36e194564be9a8270210/internal/obd/db.go) were inspected: its "ready" result maps software IDs/families and can fall back to programming date, **not exact HmiMain validation**. Release metadata/source inspection is not testing or endorsing the executable, its classification, or its suggested firmware-update procedure. No checksum is listed because that executable was not downloaded.
