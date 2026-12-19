# Offline CIC checks

Run [cic.py](../cic.py) from the repository root using Python 3.9 or newer. On Windows, replace `python3` with `py -3`. No dependencies, internet connection, vehicle adapter or administrator access are required. Each command prints the [guide release](../.github/cic-progress-state.json) it uses.

The tool reads local files. It never connects to the car, runs an installer, copies files to a stick or uploads data. Keep downloads, coding traces, logs and all identity material outside this public repository.

## Look up a firmware profile

Use the identifiers from [your installed CIC](TROUBLESHOOTING.md#checking-cic-type-and-version). These are examples, not inferred values for any particular car.

```sh
python3 cic.py firmware B1107-501-1121A
python3 cic.py firmware B1107-501-1121A --family CIC_L6_1107 --build 11 --dsp 2363004
```

The first command returns two possible entries and a hold. The second matches one row of the [profile table](COMPATIBILITY.md). Use the **original DSP image size in bytes**. A map version, chassis or coding index such as `CIC.C1A` cannot substitute for the four fields.

If you already have the extracted `HmiMain` and `dvd_dm642.bin` from the same head unit, supply their folder. The checker looks for a single distinct build string and reads the DSP file size. It does not parse a raw flash dump. A missing or ambiguous string needs manual review.

```sh
python3 cic.py firmware --extracted "/path/to/extracted" --trace "/path/to/FSW_PSW.TRC"
```

The optional `--trace` also works with manual identifiers. Supply an original CIC NCS Expert trace with each parameter and value on successive lines. The checker reports only recognized states for `REMOTE_HMI`, `SVS` and `MIC_OVER_MOST`. Missing, conflicting or inactive `REMOTE_HMI` results in a hold. Verify voice settings against the actual wiring. Without a trace, coding stays unchecked.

**A profile match does not establish vehicle compatibility.** The 12.15 checker flags the unresolved `0947B` menu reports and the untested `1123Q` build for review even when all fields match.

## Verify downloads and fresh USB contents

Keep the [installer and recovery ZIPs](DOWNLOADS.md#download-list) in the same downloads folder under their original names. The first command checks both archives against [SHA256SUMS](../SHA256SUMS). The second also compares two prepared folders with the verified archives.

```sh
python3 cic.py usb "$HOME/Downloads"
python3 cic.py usb "$HOME/Downloads" --installer /Volumes/CIC --recovery /Volumes/RECOVERY
```

For Windows PowerShell, an equivalent example is

```powershell
py -3 cic.py usb "$HOME\Downloads" --installer E:\ --recovery F:\
```

Use either media option alone if you have one stick connected. Always supply both ZIPs. Select the actual volume root and confirm FAT32 yourself. Folder checks cannot determine partition format, physical separation or USB port health.

- The installer check expects the original release layout and unchanged files, including the supplied settings. Run this check **before** optional customizations or use in the car. Extra switches, old reports and missing defaults warrant review. Common macOS and Windows filesystem metadata is ignored.
- Under `MFI`, the USB check verifies only the presence of two nonempty regular files with the expected names. It never reads their contents. A mislabeled HTML download or invalid identity can pass. Confirm [identity requirements](DOWNLOADS.md#mfi-identity) independently.
- The recovery check accepts the original recovery script alone or with its license. Keep it separate from the installer. Both use the filename `copie_scr.sh`.

## Review a report privately

```sh
python3 cic.py log /Volumes/CIC/CPLINSTALL.TXT
python3 cic.py log "/path/to/plugin.log" "/path/to/cicplay.log"
python3 cic.py log /Volumes/RECOVERY/CPLRECOVERY.TXT
```

Only pass individual plain-text `.txt` or `.log` reports up to 16 MiB. Results are numbered in argument order. The tool prints predefined explanations without quoting log lines. Review the original locally for context and unfamiliar failures. For an appended recovery report only the last session is evaluated.

A recognized error takes priority over a reboot or unchanged status. A runtime log without a known fault remains inconclusive. A reported completion cannot establish that the menu, USB, calls or recovery actually work. See [troubleshooting](TROUBLESHOOTING.md) before retrying.

## Exit codes and tests

| Exit | Meaning |
|---|---|
| 0 | The requested checks passed or a recognized completion was reported. Other prerequisites still apply. |
| 1 | A mismatch, incomplete evidence or a known issue needs review. |
| 2 | Invalid input, unreadable file, failed archive verification or inconsistent guide data. |

Run `python3 -m unittest discover -s tests -v` for the offline tests. They use temporary synthetic fixtures and the repository's own profile table. When updating the guide, keep the release state, checksums, profile heading, rows and caveats in sync.
