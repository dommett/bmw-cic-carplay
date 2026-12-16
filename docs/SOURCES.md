# Source audit and release status

[Golden path](../README.md) | [Files](DOWNLOADS.md) | [Vehicle reports](COMPATIBILITY.md) | [Troubleshooting](TROUBLESHOOTING.md)

## What was reviewed

Research snapshot: **16 December 2026**. The baseline covered main-thread pages 1-22; this check re-read pages 21-22 and continued through **page 26/post 519**, plus the five edited author/patch posts listed in the monitoring skill. NBT-look was read through **page 2/post 29**. Read browser-visible text, including corrections and useful quotes; videos/images were not exhaustively transcribed. No software was executed or tested on a vehicle for this repository. Post numbers can change; linked post IDs are the stable references.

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
[26](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-26).

Additional primary discussion: [NBT ID4 look for CIC](https://spoolstreet.com/threads/nbt-id4-look-for-cic.11729/) / [page 2](https://spoolstreet.com/threads/nbt-id4-look-for-cic.11729/page-2). Also reviewed the [opening post of the linked CP installation guide](https://spoolstreet.com/threads/apple-carplay-running-on-cic-native.11739/post-146431): it now recommends official 12.14 and withdraws its earlier all-in-one overlay because that replaced the F30 `1123S` profile.

Cross-check: Z4-forum [page 1](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/), [page 2](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/page-2) and new [page 3](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/page-3), through **post 52**. The [12.14 E89 update](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/post-2198112) reports continued strong performance but explicitly says wireless/AEC were not tested; the [final reply](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/post-2198116) confirms steering-wheel Siri and no simultaneous radio/CP yet. This is the same Spoolstreet participant cross-posting, not independent vehicle validation.

Bimmerpost/E90Post and Bimmerfest searches did not locate a newer native CIC package. The relevant-looking [F10 Bimmerpost discussion](https://f10.bimmerpost.com/forums/showthread/1856670/apple-carplay-module-for-2011-cic) and [Bimmerfest retrofit thread](https://www.bimmerfest.com/threads/carplay-android-retrofit-for-cic-idrive-bimmertech-version-and-it%E2%80%99s-amazing.1391271/) describe hardware modules, not this solution. A [car1337 result](https://car1337.com/threads/cic-android-auto.1547/) was inaccessible (HTTP 403) and was not used as evidence. Search results are not proof that no other release exists.

## Release hierarchy: do not mix the projects

| Project/artifact | Status at snapshot | Decision |
|---|---|---|
| **scrypt_tokens `cic_cpl-2026.12.14.zip`** | Official full CP release, published 15 December, with public source, 18 HmiMain profiles, initial mic/echo support and RTL8821CU wireless | Current base. [Author](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146453), [release](https://github.com/wdijahah/bmw-cic-mmi/releases/tag/2026.12.14). Initial fixes are not a guarantee of clear calls or stable USB. |
| **rmrbpt `CPL.zip` / old 12.11 base** | Historical connection workaround | NTB16 fix is included in official 12.14; do not overlay the old library. [Original report](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146261), [merged source fix](https://github.com/wdijahah/bmw-cic-mmi/pull/4). |
| Camera/PDC/roller fixes on source `main` | Merged 16 December, **after** the release tag | [wdijahah/bmw-cic-mmi#5](https://github.com/wdijahah/bmw-cic-mmi/pull/5) reports tested F11 `1123B` fixes; not in the published 12.14 ZIP. |
| China-process-name, seamless AA/CP switching and universal-stick proposals | Open source PRs, not a released package | [wdijahah/bmw-cic-mmi#6](https://github.com/wdijahah/bmw-cic-mmi/pull/6), [wdijahah/bmw-cic-mmi#7](https://github.com/wdijahah/bmw-cic-mmi/pull/7), [wdijahah/bmw-cic-mmi#8](https://github.com/wdijahah/bmw-cic-mmi/pull/8). Do not treat uncompiled/untested proposals as shipped fixes. |
| josemalm32 Android Auto 1.1.2 | Separate released Android-phone implementation | Not an iPhone/CarPlay installer. [upstream release](https://github.com/josemalm32/bmw-cic-androidauto/releases/tag/1.1.2). |
| Early pvalerio AA CustomV3 packages | Superseded by upstream AA changes | Do not prefer old custom packages over upstream. [edited post 21](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-145800). |
| Third-party "full package" mirrors | Ambiguous provenance/version, sometimes conflated with AA in replies | Not used as canonical downloads. See [confusion in posts 331-336](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-17). |

For refreshing this guide, check the **edited author post and attachment bytes**, then later author replies. A later comment date or ZIP timestamp is not necessarily a later complete release.

## Source code found

**The author's actual CarPlay source is now public: [wdijahah/bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi), under `cpl/`.** The edited release posts and [new announcement](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146453) establish provenance. The old `wdijahah/bmw-cic-androidauto` URL redirects there; it is not the separate josemalm32 repository.

Release **2026.12.14** points to commit [`91ef794abfe016371a335b19d0b06bb0834ae445`](https://github.com/wdijahah/bmw-cic-mmi/tree/91ef794abfe016371a335b19d0b06bb0834ae445). Use that revision when comparing release behavior, rather than assuming development `main` is identical. In particular, NTB16 [wdijahah/bmw-cic-mmi#4](https://github.com/wdijahah/bmw-cic-mmi/pull/4) is included in the tag; the later F11 camera/PDC fix is not.

The [tagged build guide](https://github.com/wdijahah/bmw-cic-mmi/blob/2026.12.14/cpl/README.md) specifies recursive submodules; appropriately licensed **QNX Momentics 6.3.0 SP3 SH4 GNU tools**, **TI C6000 7.4.24**, Python 3.9+ and Pillow. Build with `cpl/tools/build.py`, setting `QNX_HOST`, `QNX_TARGET`, `TI_CGT`, `DSP_BUILD`, `ICONS_DIR` and, only for an authorized identity outside Git, `MFI_DIR`. Without `MFI_DIR`, the built stick omits the identity. Toolchain access and code licensing do not grant rights to MFi material.

`cpl` is GPL-3.0 **except `cpl/src/dsp`**, which retains PolyForm Noncommercial 1.0.0 terms; shared/third-party components have their own notices. `aa/` is separate. Installer/recovery source and downloaded archive settings were inspected; we did not reproduce the build or audit the entire source/binaries.

| Public source | What it actually provides |
|---|---|
| [wdijahah/bmw-cic-mmi/cpl](https://github.com/wdijahah/bmw-cic-mmi/tree/2026.12.14/cpl) | Author's actual native **CarPlay** plugin/runtime, installer, DSP changes, wireless implementation and build tooling; [shared components](https://github.com/wdijahah/bmw-cic-mmi/tree/2026.12.14/com) include decoder and Realtek firmware. |
| [josemalm32/bmw-cic-androidauto](https://github.com/josemalm32/bmw-cic-androidauto) | Real CIC **Android Auto** plugin/DSP/installer/build source. PolyForm Noncommercial license; preserve upstream terms/notices. |
| [gpawlowicz/bmw-cic-carplay](https://github.com/gpawlowicz/bmw-cic-carplay) | Fork with experimental `feature/carplay-cic-native` and `feature/carplay-ccpa` branches; no verified matching release. **Not the source of scrypt_tokens' working binary.** |
| [AirisRX/bmw-cic-carplay](https://github.com/AirisRX/bmw-cic-carplay) | Previously diagnostics/planning, not the released receiver; returned 404 during this check. Do not rely on its older feasibility conclusions. |
| [pvalerio's cicbridge attachment](https://spoolstreet.com/attachments/wireless-carplay-pi-zip.118066/) | Python bridge/receiver scripts plus setup/README and experimental mirroring libraries; source is attached to the [original forum post](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146205), not a verified standalone GitHub project. |
| [Roylyl/MacPlay](https://github.com/Roylyl/MacPlay) | macOS CarPlay receiver source, not a CIC plugin; identity rights are separate from code licensing. [Provenance caveat](DOWNLOADS.md#mfi-identity). |
| [snusbandit/cic-info-win](https://github.com/snusbandit/cic-info-win) | Diagnostic/readiness source; not a CarPlay implementation. |
| [josemalm32/cic-plugin-framework](https://github.com/josemalm32/cic-plugin-framework) | Separate early CIC framework. Its [author's WIP post](https://spoolstreet.com/threads/wip-cfw-%E2%80%93-a-small-plugin-framework-for-cic.11732/post-146304) describes emulator/host tests and unresolved in-car rendering. Not a CP prerequisite. |

### Android Auto, only if you also need it

Latest upstream release located: **1.1.2**, published 2 December 2026, [release notes](https://github.com/josemalm32/bmw-cic-androidauto/releases/tag/1.1.2), [AAPlugin-1.1.2-usb.zip](https://github.com/josemalm32/bmw-cic-androidauto/releases/download/1.1.2/AAPlugin-1.1.2-usb.zip).

Observed archive: **262,688 bytes**, SHA-256 `a313910725e2f279836c92a078ebedb55bd27a686c1a494a8ebc86f9ba64c9bc`. Its certificate filenames are `AAHU.CRT`/`AAHU.KEY`, **not** CarPlay's MFi filenames. Keep the installer media distinct. The AA ZIP was inspected without executing it.

For source builds follow upstream [build instructions](https://github.com/josemalm32/bmw-cic-androidauto#readme): recursive checkout, appropriately licensed QNX Momentics 6.3.x SH toolchain, Python 3.8+, and `python tools\build.py`. Do not assume this builds the forum CarPlay binary. Development `main` contains changes beyond 1.1.2, including an uninstaller; an unreleased commit is not a new tagged release.

## Wireless is not the golden path

**Verify wired installation first**, then choose one of these public, still experimental routes. Factory Combox alone does not provide the required Wi-Fi receiver.

### Direct RTL8821CU

Official **12.14** includes the driver/firmware. The [tagged author guide](https://github.com/wdijahah/bmw-cic-mmi/blob/2026.12.14/cpl/README.md#wireless) names **TP-Link Archer T2UB Nano (RTL8821CU Wi-Fi + Bluetooth)** as tested. Other RTL8821CU combo devices are untested; **RTL8811CU, RTL8812BU and RTL8188 are unsupported**. Verify the actual chipset, not just a similar product name.

After installing the full release, replace the phone cable with that dongle in the glovebox port, open CarPlay/Connect and pair from the iPhone's **Settings > General > CarPlay** available-car list, allowing Bluetooth/Wi-Fi prompts. The author's guide does not document a separate manual SSID/password setup. Firsthand [wireless report](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146507) notes faint crackling; an [E70 owner](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146584) found wireless worked in an initial short test while wired USB repeatedly hung. Neither establishes long-term reliability or fixes every audio issue.

Generic Carlinkit-style CP adapters remain a different protocol/device class, not interchangeable with the supported Wi-Fi/BT stick. The [E87 report](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146385) has wired CP but failed generic adapters. SAVIO TR-19 reports concern **Android Auto**, not this CarPlay path.

### Raspberry Pi Zero 2 W alternative

pvalerio now supplies [Wireless-CarPlay-Pi.zip](https://spoolstreet.com/attachments/wireless-carplay-pi-zip.118066/) in the [updated original post](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146205). Its README names **Z4 E89** testing. The [later update](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146495) adds Siri/mic audio against 12.14. This is a more involved community bridge, not an official ready-flashed image.

1. Establish working wired CP; obtain **Pi Zero 2 W**, short micro-USB **data** cable and a spare microSD. Use **8 GB+** per the archive README (the forum post says 2 GB+).
2. Flash the official [DietPi Raspberry Pi 64-bit image](https://dietpi.com/#download), Debian 13; enable Wi-Fi/country in `dietpi.txt` and configure home Wi-Fi in `dietpi-wifi.txt`, following [DietPi's preparation guide](https://dietpi.com/docs/install/). Formatting erases that SD card.
3. Copy only `cicbridge` to the boot partition. Add your authorized identity privately under `cicbridge/MFI`; none is included. Do **not** copy the ZIP's loose `libcicplay.so` into the CIC installer for ordinary wireless CP.
4. First boot on a separate power supply, finish DietPi's own first-run/SSH setup and change its default password. Review the script before running **`bash /boot/firmware/cicbridge/setup.sh` on the Pi**. It installs packages, changes boot/network/service settings and reboots into a read-only-root configuration; it is not a script to run on the car or your PC.
5. Connect the Pi's middle **USB data** port, not PWR, to glovebox USB; wait about a minute. Select CIC CarPlay > Connect; on iPhone select **CIC CarPlay** in Settings > General > CarPlay and confirm pairing/CarPlay.
6. For diagnosis use the archive's `cblog`/`cbsave` instructions. For an update, `cbrw` reboots writable; replace the scripts and rerun setup to restore read-only mode. Read-only root reduces power-cut risk, not an absolute guarantee against corruption; pairing/boot data can still be written.

Keep the SD card, Wi-Fi configuration and identity private. Optional `cicmirror` plus the loose **12.14-only** `libcicplay.so` enables the author's experimental landscape screen-mirroring branch; it is less stable, can need retries and is **not part of official 12.14**. Do not mix it into the golden path. Only test video while safely parked.

## NBT ID4 appearance is separate and unreleased

BoostMakers' [announcement](https://spoolstreet.com/threads/nbt-id4-look-for-cic.11729/post-146283) reports an HMI skin/animation modification tested on their **E90 C1A**. It is not a replacement NBT head unit, a CarPlay release, or required for native CP.

[Post 7](https://spoolstreet.com/threads/nbt-id4-look-for-cic.11729/post-146292) says distribution is planned but each HMI version needs adaptation; plugin activation is required. [Post 13](https://spoolstreet.com/threads/nbt-id4-look-for-cic.11729/post-146335) explains the working name "Sport," switchable factory/ID4 appearance, animation choices and a custom drawing engine; switching appearance does not require reboot.

Through **page 2/post 29**, the thread still contains **no public installer/source download**; the author answers ["Not yet"](https://spoolstreet.com/threads/nbt-id4-look-for-cic.11729/post-146516) in the release discussion. Do not install an unrelated "ID4" firmware package or wait for this skin to install CarPlay.

## Evidence limits and redistribution

Vehicle claims are first-person reports with qualifications, not a manufacturer support list. Exact phone/firmware strings are reported as written. No long-term thermal, battery-drain or reliability assessment was established. A good short test is not a longevity guarantee.

Only documentation and observed checksums are stored here. Author binaries are linked, not mirrored; no MFi identity/private key, firmware image or third-party source tree is bundled. Downloads were statically inspected; none was run against a vehicle. This preserves provenance without implying redistribution permission, endorsement, or a complete source-code audit.

### Prerequisite documentation cross-check

The version/coding prerequisites additionally use the [BimmerCode manual](https://bimmercode.app/manual/), [vehicle support](https://bimmercode.app/vehicles/), [adapter matrix](https://bimmercode.app/adapters/), community [NCS Expert](https://github.com/bmcodex/bmw-oem-tools-documentation/blob/main/docs/tools/ncs-expert.md) / [E-Sys](https://github.com/bmcodex/bmw-oem-tools-documentation/blob/main/docs/tools/e-sys.md) overviews and a [detailed NCS workflow](https://bimerpro.de/en/blogs/bmw-diagnose-software-blog-ista-inpa-esys/ncs-expert-codieren-anleitung-e-serie). These establish tool/connection workflows, not universal head-unit compatibility or permission to redistribute coding software.

[CIC-Info Windows v0.1.0](https://github.com/snusbandit/cic-info-win/releases/tag/v0.1.0), published 14 December 2026, has an executable asset. Its [quick start](https://github.com/snusbandit/cic-info-win/blob/f7e557f574d99407d9cb36e194564be9a8270210/README.md) and [assessment source](https://github.com/snusbandit/cic-info-win/blob/f7e557f574d99407d9cb36e194564be9a8270210/internal/obd/db.go) were inspected: its "ready" result maps software IDs/families and can fall back to programming date, **not exact HmiMain validation**. Release metadata/source inspection is not testing or endorsing the executable, its classification, or its suggested firmware-update procedure. No checksum is listed because that executable was not downloaded.
