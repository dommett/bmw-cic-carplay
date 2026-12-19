# Reported vehicle compatibility

[Golden path](../README.md) | [Troubleshooting](TROUBLESHOOTING.md)

**"Working" below means a firsthand public CarPlay report, not independent testing or complete feature certification.** These are not Android Auto reports. Model year/chassis alone cannot establish compatibility: retrofits, exact HmiMain/DSP builds, coding, audio equipment and phone software matter.

E9x reports updated **19 December 2026**. Broader survey through **18 December**. Older 12.11/12.14 reports remain historical evidence, not proof that each owner retested 12.15. Source-profile support and a successful vehicle test are listed separately.

## 2013 E92 M3

**Likely a candidate with original Professional Navigation. No M3 installation confirmed in the sources reviewed.** [BMW's North American head-unit guide](https://bmwtechinfo.bmwgroup.com/sib_attachments/B65%2009%2016%20Head%20unit%20overview_2_2019.pdf) lists CIC High with option 609 for E92 coupes through end of production. A 2012 build date does not identify the software running today.

### Check from the driver's seat

1. While parked, open **Navigation → Options → Navigation system version**. Record the whole line. On a North American car, **PREMIUM** points toward CIC High. The map year cannot identify the HmiMain build. Check the original equipment list for **609** if available. [2013 M3 manual, Navigation](https://carmanuals2.com/bmw/m3-coupe-2013-owner-s-manual-55072/page-145/).
2. Find the USB socket **inside the glovebox**. With a plain FAT32 stick holding only a supported music file, check **CD/Multimedia → Music collection → Options → Music data import/export** for USB import. If you’re comfortable adding one track to the collection, choose **Import music (USB)** to confirm the port reads data. Otherwise, stop at the menu and leave the data test pending. The center armrest socket serves a different function. [2013 M3 manual, Music collection](https://www.carmanualsonline.info/bmw-m3-coupe-2013-e92-owner-s-manual/?srch=usb).

### Before spending money or writing to the car

- Confirm you can supply an [authorized MFi identity](DOWNLOADS.md#mfi-identity). [Upstream's reply to an individual owner](https://github.com/wdijahah/bmw-cic-mmi/issues/22) points to community resources but does not establish permission to use a third-party key. If you cannot meet this requirement, stop here.
- Without equipment, ask an E-series BMW specialist for a **read-only identification and coding backup**. For DIY, see [Windows, K+DCAN and NCS Expert](TROUBLESHOOTING.md#obd-ii-equipment-and-preparation). NCS Expert groups the E92 under [E89](https://www.bimmerguide.de/mit-ncs-codieren/). Skip the F-series version checker.

> Please identify my CIC variant, record the software IDs and coding index, and save the original CIC trace. Report REMOTE_HMI, SVS and MIC_OVER_MOST where present. If available, include the HmiMain family, full identifier and build number, and DSP image size. Please leave coding and firmware unchanged.

Keep the trace private. If you only get a label like `CIC.C1A`, ask the maintainer how to confirm the [exact profile](#official-1215-source-profiles) before proceeding. OBD identification may not expose it. A missing match, existing faults or an unverified USB port are reasons to pause. Do not use the installer as a compatibility test.

Once the checks pass, follow the [coding and recovery precautions](../README.md#prerequisites---before-the-usb-installer). Start wired, using a direct data cable. Test audio, Siri, both sides of a call, steering controls, return to iDrive and any fitted parking aids while stationary. Check reconnection after the next cold start before relying on it.

## Positive CarPlay reports

| Vehicle as reported | Unit/setup and demonstrated result | Important qualification | Evidence |
|---|---|---|---|
| 2013 US E92 **328i** | CIC HIGH, DSP 2363004, Combox, HiFi, iPhone 15 Pro. Wired connection succeeded after trying more cables. | Tried 12.14 and 12.15. Owner did not specify which succeeded, exact HmiMain, call quality or sustained reliability. This is a different model from the M3. | [Setup and initial timeout](https://github.com/wdijahah/bmw-cic-mmi/issues/31), [owner follow-up](https://github.com/wdijahah/bmw-cic-mmi/issues/31#issuecomment-7848508207) |
| 2012 E93 | CIC HIGH, `CIC_L6_1107 B1107-501-1121A`. Owner describes wired and T2UB Nano use on 12.15. | Controller feature request, limited evidence of operation. No M3 designation or call test. | [Owner report](https://github.com/wdijahah/bmw-cic-mmi/issues/23) |
| Z4 E89; includes a 2011 car | C1A; 12.11 native display/music/GPS/PDC reports; pvalerio now supplies E89-tested Pi wireless scripts | Initial mic/echo support is now public in 12.14, not a guarantee of clear calls on every E89. | [C1A](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146046), [working update](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146053), [2011 car](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146088), [Pi package/test](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146205), [12.14](https://github.com/wdijahah/bmw-cic-mmi/releases/tag/2026.12.14) |
| 2012 E88 | CIC.C1A; CarPlay working after correcting identity downloads | Earlier E88 posts about AA alone were not counted as CarPlay confirmation. | [post 366](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146341) |
| 2011 E87 118d | CIC HIGH C1A; native CP 12.11 wired working | Generic wireless adapters did not work. | [post 403](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146385) |
| 2008 E93 | Retrofitted CIC C1A, no Combox; connection, maps/music, later described as solid | Same owner's E90 is unstable; do not generalize across E9x. | [installation](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146173), [follow-up](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146303) |
| E60 | CIC C1A with Combox; CarPlay and calls connect; another Individual-audio report describes working Siri/PDC | Caller hears echo in C1A/Combox report. Separate C09 car fails below. | [C1A/Combox call test](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146301), [Individual-audio report](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146319) |
| 2009 E61, `B1107-501-1123I` Build 23 | Guide author confirms working CarPlay after adding the profile; that profile is now in official 12.14 | Earlier `noHMI` failure retained below. Do not reuse the old all-in-one overlay: its author says it replaced the F30 `1123S` profile. A profile fix is not a full-feature certification. | [Owner's updated guide/correction](https://spoolstreet.com/threads/apple-carplay-running-on-cic-native.11739/post-146431) |
| 2009 650i | Native CarPlay installed; owner reports good integration | Body/chassis, firmware and complete call testing not specified. Do not infer E63 versus E64. | [post 298](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146245) |
| 2013 E70 X5 | Combox + Logic7 + aftermarket display; voice, steering controls and audio work | Hybrid aftermarket-screen setup, not evidence for every stock E70 configuration. | [post 271](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146217) |
| 2010 F10 530d N57 | CIC Professional, HiFi, no Combox; 12.11 video/music/navigation working after REMOTE_HMI coding | Missing mic/call audio reported afterward. | [working setup](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146121), [call limitation](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146127) |
| 2012 F10 | CIC HIGH + Logic7; owner reports working CarPlay | Package version not stated. Requested selectable OEM Bluetooth audio mode is **not** an implemented feature; owner reports silence when selecting BT while CP forces AUX. | [Firsthand report](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146541) |
| 2010 F11 535d | CarPlay working on second attempt after REMOTE_HMI enabled | Firmware detail/long-term reliability not supplied. | [post 208](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146146) |
| 2012 F11 with Combox | Unpatched 12.11 works with iPhone 17/iOS 27.2 | A different 2012 F11 build has no video; see below. | [post 315](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146262) |
| 2011 F11 | CIC HIGH `1123B` Build 14, SWFL 008.017.002, DSP 2363004; contributor reports tested PDC/camera return, skip and roller fixes | **Included in official 12.15**, not 12.14. Not a full-feature certification for every F11. | [wdijahah/bmw-cic-mmi#5](https://github.com/wdijahah/bmw-cic-mmi/pull/5), [release](https://github.com/wdijahah/bmw-cic-mmi/releases/tag/2026.12.15) |
| 2012 F20 | Owner reports working CP; no-brand 32 GB FAT32/MBR install stick | Track buttons fail; re-entry needs disconnect/reconnect. Version unspecified; not complete control support or a universal USB-capacity rule. | [Vehicle/controls](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146488), [USB stick](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146494) |
| F30 with Combox | CarPlay working; initially long first connection | Another F30 user needed the community library patch for iPhone 17/iOS 27.2.1; calls routed over BMW Bluetooth. | [post 158](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146089), [patch report](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146261) |
| 2012 F25 X3 | CarPlay working through glovebox USB | BMW Bluetooth interfered with CP calls; echo remains. A 2011 F25 fails profile matching below. | [owner thread](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146271), [working follow-up](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146279), [calls/echo](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146379) |
| F07 | CIC HIGH + T2UB Nano wireless CarPlay working | Spotify cuts out; owner mentions unspecified custom tweaks. Version not stated; partial wireless evidence, not a reproducible tweak recipe. | [Firsthand report](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146610) |
| F11 with Combox | Failed 12.14-to-12.15 upgrade recovered after uninstall, then fresh 12.15 installation | Owner confirms this narrow workaround; not a mandatory upgrade step or proof of long-term USB reliability. Recovery removes the installed identity. | [Failure](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146635), [advice](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146655), [same-owner confirmation](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146741) |

The Z4-forum [initial test](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/post-2197639), [updated controls](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/post-2197664) and [call-audio follow-up](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/post-2197778) corroborate the E89 account, but are the same participant cross-posting, **not an additional independent vehicle test**.

That owner now [reports running 12.14 with continued strong performance](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/post-2198112), explicitly **without testing its new wireless/AEC features**, and [confirms steering-wheel Siri/phone controls](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/post-2198116). This does not certify echo cancellation or long-term reliability.

## Partial, failed or unsupported cases

| Vehicle/unit | Observed outcome | Consequence |
|---|---|---|
| 2006 E90, retrofitted CIC C1A, no Combox | Connects with maps/music, then disconnects after 1-2 minutes with `iAP2 ended: LINK_LOST`; digital audio remains broken until reboot despite multiple cables | **Partial, unstable**, not a blanket E90 success. [Owner's comparison with working E93](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146303). |
| E61, retrofitted CIC C1A | Connects, but picture flickers at about 30-second intervals | Partial, unresolved. [post 186](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146119). |
| 2009 E61 C1A, `B1107-501-1123I` | Historical pre-profile failure: phone permission succeeds, but `O:noHMI` and no CIC picture | Now a working patched-profile report above, and official 12.14 lists this profile; do not describe the old failure as current universal incompatibility. [Original report](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146407), [build](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146412). |
| May 2012 F11 530d, `B1107-501-1123Q` | Historical authentication/audio success but missing HmiMain/video profile | **12.15 adds Build 41**, explicitly not car-tested in the tagged guide. No owner retest found; not yet a confirmed vehicle success. [Original failure](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146125), [profile](https://github.com/wdijahah/bmw-cic-mmi/blob/2026.12.15/cpl/README.md#supported-hmimain-builds). |
| 2011 F25 | No matching HmiMain profile/no video | Unconfirmed for that exact build. [post 406](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146388). |
| 2009 E60 C09 | Installation fails; firmware later identified as C09 | No working C09 evidence in these reports. [failure](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146153), [C09 identification](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-11). |
| 2011 F02, `B1203-490-1143A`, Combox | Installer still does not run; glovebox USB music, DVD/HDD music also fail; Music Collection > OPTION > Free Memory shows "No information available" | Existing native-function faults warrant specialist diagnosis. Owner's AI-assisted hardware-fault conclusion is **unverified**; this is not a universal compatibility test. [Original](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146305), [build](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146672), [follow-up](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146914). |
| F11, production 12/2010, software `M12162A` | 12.14 with iPhone 17 Pro: smooth UI/connection, but faint echo, distant/muffled voice, no steering skip, USB restart/crash after about 20 minutes | **Partial, unstable**; do not turn the initial success report into a clean bill of health. [Initial report](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146532), [follow-up](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146561). |
| US-market E70 X5 35d, CIC HIGH, DSP 2363004 | 12.14, iPhone 17 / 17 Pro Max, reported iOS 27.2.1: repeated wired hangs during music/nav/calls; 8/8 USB recovery attempts fail until CIC reboot | Short T2UB Nano wireless test worked; not a long-term wireless certification or proof that all E70s fail. [Detailed owner report](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146584). |
| 2012 China-market F30 320i, CIC HIGH `1215A` | 12.14 fails with `auxsrc dec2`/video input error; owner reports wired CP after a local process-name binary patch | **12.15 includes `CicHighAsnSecond` handling** independently of the closed/unmerged PR. No matching owner retest found; profile/code presence is not regional vehicle certification. [wdijahah/bmw-cic-mmi#6](https://github.com/wdijahah/bmw-cic-mmi/pull/6), [release](https://github.com/wdijahah/bmw-cic-mmi/releases/tag/2026.12.15). |
| F11 with Combox, `1123S` | 12.15 wired sessions hang after roughly 8-22 minutes; automatic USB recovery fails | Still unstable; reboot restores operation, not the root cause. [Firsthand 12.15 report](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146757), [logged recovery issue](https://github.com/wdijahah/bmw-cic-mmi/issues/25). |
| 2010 E92 LCI, retrofitted CIC/Combox, C08 | Latest-package attempt does not detect iPhone despite data cable; AA works | No successful CP retest after a firmware change. AA success does not prove CP support; do not flash blindly. [Report](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146765). |
| 2011 E90 CIC HIGH, `0947B` Build 51 / DSP 2026684 | Official 12.15 patches/installs, but CarPlay menu absent despite reported REMOTE_HMI activation; second owner reproduces | **Profile listed is not working-vehicle confirmation.** Runtime registration/coding cause remains unresolved; no fixed release located. [wdijahah/bmw-cic-mmi#33](https://github.com/wdijahah/bmw-cic-mmi/issues/33). |
| E90 CIC, `B0909-500-0920E` Build 84 | DSP patch fails with unknown image | Build is not in the 20-profile list; maintainer assessment needed, not another vehicle's firmware. [wdijahah/bmw-cic-mmi#35](https://github.com/wdijahah/bmw-cic-mmi/issues/35). |
| CIC Business/MID | Maintainer says unsupported; lacks the necessary DVD decoder path | **Do not install assuming it is CIC HIGH.** [posts 182-183](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146116). |
| CCC, NBT, NBT EVO | Different head-unit platforms | Not targets of this CIC HIGH package; no compatibility inferred. |

## Firmware and phone boundaries

The author reports testing **C13 and C1A** ([announcement](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146038)). A separate **C16** owner reports working CarPlay with call echo ([post 257](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146201), [audio tests](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146297)); the vehicle was not specified, so no model was added from that evidence.

These are not blanket firmware-family approvals. Map year, vehicle I-level and a C1A label do not identify the exact HmiMain binary. Prefer an exact working build match and retain your own diagnostic details.

Phone/iOS strings in this guide are the versions reported by the posters, not independently reproduced tests. The optional connection patch is not evidence that every iPhone 17 needs it. Requests to try an E92/M3, AA-only successes, and an intention to install were **not** counted as confirmed native CarPlay models.

## Official 12.15 source profiles

Exactly **20** profiles are listed in the [tagged CP README](https://github.com/wdijahah/bmw-cic-mmi/blob/2026.12.15/cpl/README.md#supported-hmimain-builds). This is an upstream implementation-support list, **not 20 independently confirmed vehicle setups**. Match family, full build string, build number and DSP size. For example, `1121A` appears under both L5 and L6 with different build numbers. New `0947B` has unresolved missing-menu reports; new `1123Q` is explicitly **not car-tested**.

| Family | HmiMain identifier | Build | DSP image bytes |
|---|---|---:|---:|
| `CIC_L6_Release` | `B1003-500-0947B` | 51 | 2026684 |
| `CIC_L6_1009` | `B1009-500-1019C` | 91 | 2356132 |
| `CIC_L6_1009` | `B1009-500-1023AJ` | 100 | 2356132 |
| `CIC_L6_1009` | `B1009-500-1023B` | 103 | 2362232 |
| `CIC_L6_1009` | `B1009-500-1023BJ` | 106 | 2356132 |
| `CIC_L6_1009` | `B1009-500-1023C` | 107 | 2362340 |
| `CIC_L6_1103` | `B1103-500-1048A` | 43 | 2363004 |
| `CIC_L6_1103` | `B1103-500-1049A` | 44 | 2363004 |
| `CIC_L6_1107` | `B1107-501-1121A` | 11 | 2363004 |
| `CIC_L6_1107` | `B1107-501-1123B` | 14 | 2363004 |
| `CIC_L6_1107` | `B1107-501-1123C` | 15 | 2363004 |
| `CIC_L6_1107` | `B1107-501-1123I` | 23 | 2363004 |
| `CIC_L6_1107` | `B1107-501-1123L` | 32 | 2363004 |
| `CIC_L6_1107` | `B1107-501-1123Q` | 41 | 2363004 |
| `CIC_L6_1107` | `B1107-501-1123S` | 46 | 2363004 |
| `CIC_L6_1203` | `B1203-490-1135A` | 68 | 2363004 |
| `CIC_L6_1203` | `B1203-490-1143A` | 72 | 2363004 |
| `CIC_L6_1203` | `B1203-490-1215A` | 105 | 2363004 |
| `CIC_L5_1107` | `B1107-501-1121A` | 12 | 2363004 |
| `CIC_L5_1203` | `B1203-490-1207A` | 77 | 2363004 |

`1143A` is listed, but that does not resolve the F02 owner's USB installer problem. A 2011 F25 and a 2011 F11 report successful diagnostic extraction with the older `cic_version.zip` after the new dumper failed; **extraction is not successful CarPlay installation** ([F25](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146514), [F11](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146520)).
