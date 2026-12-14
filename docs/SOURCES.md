# Source audit and release status

[Golden path](../README.md) | [Files](DOWNLOADS.md) | [Vehicle reports](COMPATIBILITY.md) | [Troubleshooting](TROUBLESHOOTING.md)

## What was reviewed

Research snapshot: **14 December 2026**. Read the main Spoolstreet discussion page by page through **post 429** and the NBT-look discussion through **post 16**. Read browser-visible text, including later corrections and quoted earlier reports; videos/images were not exhaustively transcribed. No installation or vehicle testing was performed for this repository.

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
[22](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-22).

Additional primary discussion: [NBT ID4 look for CIC](https://spoolstreet.com/threads/nbt-id4-look-for-cic.11729/), one page.

Cross-check: Z4-forum [page 1](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/) and [page 2](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/page-2), especially the actual [initial install test](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/post-2197639) and [later audio fix](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/post-2197778). This overlaps a Spoolstreet participant, not independent laboratory validation.

Bimmerpost/E90Post and Bimmerfest searches did not locate a newer native CIC package. The relevant-looking [F10 Bimmerpost discussion](https://f10.bimmerpost.com/forums/showthread/1856670/apple-carplay-module-for-2011-cic) and [Bimmerfest retrofit thread](https://www.bimmerfest.com/threads/carplay-android-retrofit-for-cic-idrive-bimmertech-version-and-it%E2%80%99s-amazing.1391271/) describe hardware modules, not this solution. A [car1337 result](https://car1337.com/threads/cic-android-auto.1547/) was inaccessible (HTTP 403) and was not used as evidence. Search results are not proof that no other release exists.

## Release hierarchy: do not mix the projects

| Project/artifact | Status at snapshot | Decision |
|---|---|---|
| **scrypt_tokens `cic_cpl-2026.12.11.zip`** | Working native wired CarPlay; author update explains F-series controls/support | Use as base. [post 124](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146049), [post 160](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146091). |
| **rmrbpt `CPL.zip`** | Community binary patch for a particular connection failure | Symptom-specific optional overlay, not the latest complete release. [post 314](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146261). |
| Later microphone/echo/wireless work | Test results and developer progress, but no newer full public package located | Do not label the promised fixes as included in 12.11. [developer update](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146309). |
| josemalm32 Android Auto 1.1.2 | Separate released Android-phone implementation | Not an iPhone/CarPlay installer. [upstream release](https://github.com/josemalm32/bmw-cic-androidauto/releases/tag/1.1.2). |
| Early pvalerio AA CustomV3 packages | Superseded by upstream AA changes | Do not prefer old custom packages over upstream. [edited post 21](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-145800). |
| Third-party "full package" mirrors | Ambiguous provenance/version, sometimes conflated with AA in replies | Not used as canonical downloads. See [confusion in posts 331-336](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-17). |

For refreshing this guide, check the **edited author post and attachment bytes**, then later author replies. A later comment date or ZIP timestamp is not necessarily a later complete release.

## Source code found

**Full source corresponding to the released native CarPlay plugin was not located.** The author says they intend to clean it up/share it in [post 135](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146061) and [post 344](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146309). That is not an available repository or reproducible build.

The release does expose installer shell code (`CPL\install.sh`; root `copie_scr.sh` is encoded), metadata/XML and settings. The actual plugin/runtime are compiled `.so` files and the video payloads are binary. Static script inspection supports the documented install/recovery behavior; it cannot establish complete binary safety or reproduce the CarPlay implementation.

| Public source | What it actually provides |
|---|---|
| [josemalm32/bmw-cic-androidauto](https://github.com/josemalm32/bmw-cic-androidauto) | Real CIC **Android Auto** plugin/DSP/installer/build source. PolyForm Noncommercial license; preserve upstream terms/notices. |
| [gpawlowicz/bmw-cic-carplay](https://github.com/gpawlowicz/bmw-cic-carplay) | Fork with experimental `feature/carplay-cic-native` and `feature/carplay-ccpa` branches; no verified matching release. **Not the source of scrypt_tokens' working binary.** |
| [AirisRX/bmw-cic-carplay](https://github.com/AirisRX/bmw-cic-carplay) | Diagnostics/planning, not the released native receiver. Its older feasibility conclusions are superseded by working forum demonstrations. |
| [Roylyl/MacPlay](https://github.com/Roylyl/MacPlay) | macOS CarPlay receiver source, not a CIC plugin; identity rights are separate from code licensing. [Provenance caveat](DOWNLOADS.md#mfi-identity). |
| [snusbandit/cic-info-win](https://github.com/snusbandit/cic-info-win) | Diagnostic/readiness source; not a CarPlay implementation. |
| [josemalm32/cic-plugin-framework](https://github.com/josemalm32/cic-plugin-framework) | Separate early CIC framework. Its [author's WIP post](https://spoolstreet.com/threads/wip-cfw-%E2%80%93-a-small-plugin-framework-for-cic.11732/post-146304) describes emulator/host tests and unresolved in-car rendering. Not a CP prerequisite. |

### Android Auto, only if you also need it

Latest upstream release located: **1.1.2**, published 2 December 2026, [release notes](https://github.com/josemalm32/bmw-cic-androidauto/releases/tag/1.1.2), [AAPlugin-1.1.2-usb.zip](https://github.com/josemalm32/bmw-cic-androidauto/releases/download/1.1.2/AAPlugin-1.1.2-usb.zip).

Observed archive: **262,688 bytes**, SHA-256 `a313910725e2f279836c92a078ebedb55bd27a686c1a494a8ebc86f9ba64c9bc`. Its certificate filenames are `AAHU.CRT`/`AAHU.KEY`, **not** CarPlay's MFi filenames. Keep the installer media distinct. The AA ZIP was inspected without executing it.

For source builds follow upstream [build instructions](https://github.com/josemalm32/bmw-cic-androidauto#readme): recursive checkout, appropriately licensed QNX Momentics 6.3.x SH toolchain, Python 3.8+, and `python tools\build.py`. Do not assume this builds the forum CarPlay binary. Development `main` contains changes beyond 1.1.2, including an uninstaller; an unreleased commit is not a new tagged release.

## Wireless is not the golden path

The public base path is **wired through the glovebox USB**. The factory Combox does not add the required native Wi-Fi receiver.

- **Generic CarPlay dongles:** multiple failures; not a supported shopping list. The [E87 report](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146385) specifically has working wired CP but failed adapters. SAVIO TR-19 successes elsewhere in the thread concern **Android Auto**, not CP.
- **cicbridge / Raspberry Pi Zero 2 W:** pvalerio demonstrates wireless CP/audio and describes Pi Zero 2 W, microSD, DietPi and a USB data connection in [post 261](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146205). But [post 397](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146375) still says packaging is being finished. **No downloadable package was found through post 429**; do not invent an image/setup URL or assume a generic Pi tutorial suffices. USB power limits/audio glitches are noted.
- **TP-Link Archer T2UB Nano driver:** scrypt_tokens reports progress with bugs in [post 344](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146309); no public turnkey driver/package was located. Do not buy it assuming plug-and-play.

## NBT ID4 appearance is separate and unreleased

BoostMakers' [announcement](https://spoolstreet.com/threads/nbt-id4-look-for-cic.11729/post-146283) reports an HMI skin/animation modification tested on their **E90 C1A**. It is not a replacement NBT head unit, a CarPlay release, or required for native CP.

[Post 7](https://spoolstreet.com/threads/nbt-id4-look-for-cic.11729/post-146292) says distribution is planned but each HMI version needs adaptation; plugin activation is required. [Post 13](https://spoolstreet.com/threads/nbt-id4-look-for-cic.11729/post-146335) explains the working name "Sport," switchable factory/ID4 appearance, animation choices and a custom drawing engine; switching appearance does not require reboot.

Through **post 16**, the thread contains a demonstration and discussion, **no public installer/source download**. Do not install an unrelated "ID4" firmware package or wait for this skin to install CarPlay.

## Evidence limits and redistribution

Vehicle claims are first-person reports with qualifications, not a manufacturer support list. Exact phone/firmware strings are reported as written. No long-term thermal, battery-drain or reliability assessment was established. A good short test is not a longevity guarantee.

Only documentation and observed checksums are stored here. Author binaries are linked, not mirrored; no MFi identity/private key, firmware image or third-party source tree is bundled. Downloads were statically inspected; none was run against a vehicle. This preserves provenance without implying redistribution permission, endorsement, or a complete source-code audit.

### Prerequisite documentation cross-check

The version/coding prerequisites additionally use the [BimmerCode manual](https://bimmercode.app/manual/), [vehicle support](https://bimmercode.app/vehicles/), [adapter matrix](https://bimmercode.app/adapters/), community [NCS Expert](https://github.com/bmcodex/bmw-oem-tools-documentation/blob/main/docs/tools/ncs-expert.md) / [E-Sys](https://github.com/bmcodex/bmw-oem-tools-documentation/blob/main/docs/tools/e-sys.md) overviews and a [detailed NCS workflow](https://bimerpro.de/en/blogs/bmw-diagnose-software-blog-ista-inpa-esys/ncs-expert-codieren-anleitung-e-serie). These establish tool/connection workflows, not universal head-unit compatibility or permission to redistribute coding software.

[CIC-Info Windows v0.1.0](https://github.com/snusbandit/cic-info-win/releases/tag/v0.1.0), published 14 December 2026, has an executable asset. Its [quick start](https://github.com/snusbandit/cic-info-win/blob/f7e557f574d99407d9cb36e194564be9a8270210/README.md) and [assessment source](https://github.com/snusbandit/cic-info-win/blob/f7e557f574d99407d9cb36e194564be9a8270210/internal/obd/db.go) were inspected: its "ready" result maps software IDs/families and can fall back to programming date, **not exact HmiMain validation**. Release metadata/source inspection is not testing or endorsing the executable, its classification, or its suggested firmware-update procedure. No checksum is listed because that executable was not downloaded.
