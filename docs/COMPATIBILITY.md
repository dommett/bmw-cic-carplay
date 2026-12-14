# Reported vehicle compatibility

[Golden path](../README.md) | [Troubleshooting](TROUBLESHOOTING.md)

**"Working" below means a firsthand public CarPlay report, not independent testing or complete feature certification.** These are not Android Auto reports. Model year/chassis alone cannot establish compatibility: retrofits, exact HmiMain/DSP builds, coding, audio equipment and phone software matter.

## Positive CarPlay reports

| Vehicle as reported | Unit/setup and demonstrated result | Important qualification | Evidence |
|---|---|---|---|
| Z4 E89; includes a 2011 car | C1A; 12.11 update, native display, music, GPS, volume and PDC reported working | Some cars initially lack call/Siri audio. Later private/test fixes are not proof those fixes are in the public ZIP. | [C1A identification](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146046), [working update](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146053), [2011 car](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146088), [later call fix](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146302) |
| 2012 E88 | CIC.C1A; CarPlay working after correcting identity downloads | Earlier E88 posts about AA alone were not counted as CarPlay confirmation. | [post 366](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146341) |
| 2011 E87 118d | CIC HIGH C1A; native CP 12.11 wired working | Generic wireless adapters did not work. | [post 403](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146385) |
| 2008 E93 | Retrofitted CIC C1A, no Combox; connection, maps/music, later described as solid | Same owner's E90 is unstable; do not generalize across E9x. | [installation](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146173), [follow-up](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146303) |
| E60 | CIC C1A with Combox; CarPlay and calls connect; another Individual-audio report describes working Siri/PDC | Caller hears echo in C1A/Combox report. Separate C09 car fails below. | [C1A/Combox call test](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146301), [Individual-audio report](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146319) |
| 2009 650i | Native CarPlay installed; owner reports good integration | Body/chassis, firmware and complete call testing not specified. Do not infer E63 versus E64. | [post 298](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146245) |
| 2013 E70 X5 | Combox + Logic7 + aftermarket display; voice, steering controls and audio work | Hybrid aftermarket-screen setup, not evidence for every stock E70 configuration. | [post 271](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146217) |
| 2010 F10 530d N57 | CIC Professional, HiFi, no Combox; 12.11 video/music/navigation working after REMOTE_HMI coding | Missing mic/call audio reported afterward. | [working setup](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146121), [call limitation](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146127) |
| 2010 F11 535d | CarPlay working on second attempt after REMOTE_HMI enabled | Firmware detail/long-term reliability not supplied. | [post 208](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146146) |
| 2012 F11 with Combox | Unpatched 12.11 works with iPhone 17/iOS 27.2 | A different 2012 F11 build has no video; see below. | [post 315](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146262) |
| F30 with Combox | CarPlay working; initially long first connection | Another F30 user needed the community library patch for iPhone 17/iOS 27.2.1; calls routed over BMW Bluetooth. | [post 158](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146089), [patch report](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146261) |
| 2012 F25 X3 | CarPlay working through glovebox USB | BMW Bluetooth interfered with CP calls; echo remains. A 2011 F25 fails profile matching below. | [owner thread](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146271), [working follow-up](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146279), [calls/echo](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146379) |

The Z4-forum [initial test](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/post-2197639), [updated controls](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/post-2197664) and [call-audio follow-up](https://z4-forum.com/threads/carplay-natively-running-on-e89-cic-idrive.159341/post-2197778) corroborate the E89 account, but are the same participant cross-posting, **not an additional independent vehicle test**.

## Partial, failed or unsupported cases

| Vehicle/unit | Observed outcome | Consequence |
|---|---|---|
| 2006 E90, retrofitted CIC C1A, no Combox | Connects with maps/music, then disconnects after 1-2 minutes with `iAP2 ended: LINK_LOST`; digital audio remains broken until reboot despite multiple cables | **Partial, unstable**, not a blanket E90 success. [Owner's comparison with working E93](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146303). |
| E61, retrofitted CIC C1A | Connects, but picture flickers at about 30-second intervals | Partial, unresolved. [post 186](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146119). |
| 2009 E61 C1A, `B1107-501-1123I` | CarPlay phone permission succeeds, but `O:noHMI` and no CIC picture | Exact build/profile mismatch unresolved. [report](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146407), [build follow-up](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146412). |
| May 2012 F11 530d, `B1107-501-1123Q` | Authentication/audio, but no matching HmiMain/video profile | Not resolved by the chassis having other success reports. [post 191](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146125). |
| 2011 F25 | No matching HmiMain profile/no video | Unconfirmed for that exact build. [post 406](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146388). |
| 2009 E60 C09 | Installation fails; firmware later identified as C09 | No working C09 evidence in these reports. [failure](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146153), [C09 identification](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/page-11). |
| 2011 F02, `B1203-490-1143A`, Combox | Installer does not run; glovebox USB media also fails | Could be USB/coding/hardware, not proof of an unsupported CPU or supported profile. [post 341](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146305). |
| CIC Business/MID | Maintainer says unsupported; lacks the necessary DVD decoder path | **Do not install assuming it is CIC HIGH.** [posts 182-183](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146116). |
| CCC, NBT, NBT EVO | Different head-unit platforms | Not targets of this CIC HIGH package; no compatibility inferred. |

## Firmware and phone boundaries

The author reports testing **C13 and C1A** ([announcement](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146038)). A separate **C16** owner reports working CarPlay with call echo ([post 257](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146201), [audio tests](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146297)); the vehicle was not specified, so no model was added from that evidence.

These are not blanket firmware-family approvals. Map year, vehicle I-level and a C1A label do not identify the exact HmiMain binary. Prefer an exact working build match and retain your own diagnostic details.

Phone/iOS strings in this guide are the versions reported by the posters, not independently reproduced tests. The optional connection patch is not evidence that every iPhone 17 needs it. Requests to try an E92/M3, AA-only successes, and an intention to install were **not** counted as confirmed native CarPlay models.
