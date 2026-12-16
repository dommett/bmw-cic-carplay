# CIC CarPlay - major updates

Baseline: [14 December 2026 research](docs/SOURCES.md). Daily entries start after this baseline; quiet days are omitted. Only major releases, fixes, hardware confirmations and practical workarounds appear here. Latest 10 eventful dates; older entries remain in Git history.

## 2026-12-16
- **Release/source:** official **2026.12.14** (published 15 Dec) adds 18 profiles, NTB16 connection fix and initial mic/echo support; `nosvs.on` is the missing-voice workaround. [Author/source](https://github.com/wdijahah/bmw-cic-mmi/releases/tag/2026.12.14).
- **Wireless:** RTL8821CU/**T2UB Nano** is now supported; [Pi Zero 2 W package](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146205) is public with mic/Siri support. Both remain experimental.
- **Still unstable:** [12.14 USB hangs](https://spoolstreet.com/threads/cic-running-android-auto-native.11696/post-146584) can require CIC reboot; initial wireless workaround worked. [F11 camera/PDC/roller fixes](https://github.com/wdijahah/bmw-cic-mmi/pull/5) are merged source-only, **not in that ZIP**.
