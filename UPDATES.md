# CIC CarPlay - major updates

Baseline: [14 December 2026 research](docs/SOURCES.md). Daily entries start after this baseline; quiet days are omitted. Only major releases, fixes, hardware confirmations and practical workarounds appear here. Latest 10 eventful dates; older entries remain in Git history.

## 2026-12-19
- A [2013 E92 328i owner](https://github.com/wdijahah/bmw-cic-mmi/issues/31#issuecomment-7848508207) connected after changing cables. [E92 M3 checks](docs/COMPATIBILITY.md#2013-e92-m3) still apply.
- [Removing the stick early](https://github.com/wdijahah/bmw-cic-mmi/pull/28) can remove installed files during log collection. Wait for processing to finish.

## 2026-12-18
- **Release:** [2026.12.15](https://github.com/wdijahah/bmw-cic-mmi/releases/tag/2026.12.15) (published 16 Dec) adds experimental mirroring, remapping/F-series wheel controls, Asia-process handling and two profiles (20 total); includes the F11 camera/PDC fixes.
- **Workaround/limits:** failed F11 upgrade worked after [uninstall then fresh 12.15](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146741); back up identity first. [12.15 wired hangs](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146757) and [0947B missing menu](https://github.com/wdijahah/bmw-cic-mmi/issues/33) remain reported.
- **Wireless audio:** E89-tested [retransmission](https://github.com/wdijahah/bmw-cic-mmi/pull/10) and [clock-resampling](https://github.com/wdijahah/bmw-cic-mmi/pull/15) fixes merged; **later source, not the 12.15 ZIP**.

## 2026-12-16
- **Release/source:** official **2026.12.14** (published 15 Dec) adds 18 profiles, NTB16 connection fix and initial mic/echo support; `nosvs.on` is the missing-voice workaround. [Author/source](https://github.com/wdijahah/bmw-cic-mmi/releases/tag/2026.12.14).
- **Wireless:** RTL8821CU/**T2UB Nano** is now supported; [Pi Zero 2 W package](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146205) is public with mic/Siri support. Both remain experimental.
- **Still unstable:** [12.14 USB hangs](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146584) can require CIC reboot; initial wireless workaround worked. [F11 camera/PDC/roller fixes](https://github.com/wdijahah/bmw-cic-mmi/pull/5) are merged source-only, **not in that ZIP**.
