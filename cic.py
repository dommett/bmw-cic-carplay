"""Read-only, offline checks for the BMW CIC CarPlay guide (Python 3.9+)."""

import argparse
import hashlib
import io
import json
import re
import stat
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MIB = 1024 * 1024


def read_file(path, limit):
    if not path.is_file() or path.is_symlink():
        raise ValueError("Missing input or unexpected file type. Check the supplied paths.")
    with path.open("rb") as stream:
        data = stream.read(limit + 1)
    if len(data) > limit:
        raise ValueError(f"Input exceeds {limit // MIB} MiB. Check the file type.")
    return data


def profiles(release):
    # Keep one source of truth for the guide and the CLI. Fail closed on edits.
    guide = (ROOT / "docs/COMPATIBILITY.md").read_text(encoding="utf-8")
    version = release["release_url"].split("/")[-1]
    section = guide.split(f"## Official {version[5:]} source profiles\n")
    if len(section) != 2 or f"/blob/{version}/cpl/README.md" not in section[1]:
        raise ValueError("Release and profile guide disagree. Check the guide version.")
    rows = re.findall(
        r"^\| `(CIC_L\d_\w+)` \| `(B[\dA-Z-]+)` \| (\d+) \| (\d+) \|$",
        section[1], re.M,
    )
    if len(rows) != release["source_supported_hmimain_profiles"] or len(set(rows)) != len(rows):
        raise ValueError("Incomplete or duplicate profile table. Check docs/COMPATIBILITY.md.")
    return rows


def extracted_profile(directory):
    data = read_file(directory / "HmiMain", 64 * MIB)
    matches = set(re.findall(
        rb"\b(CIC_L\d_\w+) +(B\d{4}-\d{3}-\d{4}[A-Z]+) +Build +(\d+)\b", data
    ))
    if len(matches) != 1:
        raise ValueError("No unique HmiMain build string found. Confirm the identifiers manually.")
    dsp = directory / "dvd_dm642.bin"
    if dsp.is_symlink() or not dsp.is_file():
        raise ValueError("Missing original dvd_dm642.bin.")
    family, identifier, build = matches.pop()
    return family.decode(), identifier.decode(), build.decode(), str(dsp.stat().st_size)


def check_trace(path):
    if path.suffix.lower() != ".trc":
        raise ValueError("Select the CIC coding trace (.TRC).")
    # Only report allowlisted states. Do not echo raw vehicle data.
    lines = read_file(path, 4 * MIB).decode("latin1").splitlines()
    lines = [line.strip().lower() for line in lines if line.strip()]
    remote_ok = False
    for key in ("REMOTE_HMI", "SVS", "MIC_OVER_MOST"):
        values = {lines[i + 1] if i + 1 < len(lines) else ""
                  for i, name in enumerate(lines) if name == key.lower()}
        value = next(iter(values)) if len(values) == 1 else ""
        print(key, value if value in ("aktiv", "nicht_aktiv") else "unknown or ambiguous")
        if key == "REMOTE_HMI":
            remote_ok = value == "aktiv"
    if not remote_ok:
        print("HOLD  Verify REMOTE_HMI in the original CIC trace before installation.")
    print("Check SVS for voice and preserve the microphone routing for the actual wiring.")
    return remote_ok


def firmware(args, release):
    if args.extracted:
        if any(v is not None for v in (args.identifier, args.family, args.build, args.dsp)):
            raise ValueError("Choose either --extracted or manual identifiers.")
        family, identifier, build, dsp = extracted_profile(args.extracted)
    else:
        family, identifier, build, dsp = args.family, args.identifier, args.build, args.dsp
    trace_ok = check_trace(args.trace) if args.trace else True
    if not args.trace:
        print("Coding unchecked. Supply --trace to inspect the original CIC trace.")
    if not identifier:
        print("HOLD  Supply the full HmiMain identifier or --extracted. A coding index is insufficient.")
        return False
    if family:
        family = re.sub(r"^(CIC_L\d_\d+)_Release$", r"\1", family, flags=re.I)
    requested = (family, identifier, build, dsp)
    candidates = [row for row in profiles(release) if row[1] == identifier.upper()]
    if not candidates:
        print("HOLD  No listed HmiMain identifier. Verify the full string in docs/COMPATIBILITY.md.")
        return False
    for f, name, number, size in candidates:
        print(f"Listed  {f} {name} Build {number}, DSP {size} bytes")
    matches = [row for row in candidates if all(
        given is None or str(given).upper() == expected.upper()
        for given, expected in zip(requested, row)
    )]
    if not matches:
        print("HOLD  Family, build or DSP size conflicts with the listed profiles.")
        return False
    if None in requested or len(matches) != 1:
        print("HOLD  Confirm the family, full identifier, build number and DSP image size.")
        return False
    print("MATCH  All four fields match a listed profile. Vehicle compatibility remains unverified.")
    caveats = {
        "B1003-500-0947B": "Missing CarPlay menu reported after a completed installation.",
        "B1107-501-1123Q": "Untested in a car at the time of release.",
    }
    if identifier.upper() in caveats:
        print("REVIEW ", caveats[identifier.upper()])
        return False
    return trace_ok


def verified_archive(directory, name, hashes):
    if not (directory / name).is_file():
        raise ValueError(f"Missing {name} in the downloads directory.")
    data = read_file(directory / name, 16 * MIB)
    if hashlib.sha256(data).hexdigest() != hashes.get(name):
        raise ValueError(f"{name} failed SHA-256 verification. Check the release and download.")
    print(f"SHA-256 OK  {name}")
    # Parse only the bytes verified above. Never extract or execute the archive.
    return zipfile.ZipFile(io.BytesIO(data))


METADATA = {".DS_Store", ".Spotlight-V100", ".Trashes", ".fseventsd",
            "System Volume Information", "$RECYCLE.BIN"}
IDENTITY = {"MFI/certificate.p7b", "MFI/identity.pk8"}


def check_tree(root, archive, kind, other_script):
    """Check clean first-install media, only descending into expected directories."""
    expected = {item.filename for item in archive.infolist() if not item.is_dir()}
    if kind == "installer":
        expected |= IDENTITY
    else:
        # The guide allows copying just the recovery script.
        expected.discard("LICENSE")
    directories = {parent.as_posix() for name in expected
                   for parent in Path(name).parents if parent != Path(".")}
    problems = []
    seen = set()

    def visit(folder):
        for entry in folder.iterdir():
            rel = entry.relative_to(root).as_posix()
            info = entry.lstat()
            if stat.S_ISLNK(info.st_mode) or getattr(info, "st_reparse_tag", 0):
                problems.append("Unexpected link or reparse point. Use ordinary files.")
            elif entry.name in METADATA or entry.name.startswith("._"):
                continue
            elif rel in directories and stat.S_ISDIR(info.st_mode):
                visit(entry)
            elif rel in expected and stat.S_ISREG(info.st_mode):
                seen.add(rel)
                if rel in IDENTITY:
                    if not info.st_size:
                        problems.append(f"Empty {rel}.")
                    continue
                reference = archive.read(rel)
                with entry.open("rb") as stream:
                    actual = stream.read(max(len(reference), len(other_script)) + 1)
                if actual != reference:
                    if rel == "copie_scr.sh" and actual == other_script:
                        problems.append("Installer and recovery scripts are swapped.")
                    else:
                        problems.append(f"Changed {rel}.")
            elif kind == "recovery" and rel == "LICENSE" and stat.S_ISREG(info.st_mode):
                continue
            elif rel.lower() in ("cplset/aecrec.on", "cplset/aecrec.all"):
                problems.append("Call recording switch present. Remove it before use.")
            else:
                problems.append("Extra content. Use separate clean media without overlays or old logs.")

    visit(root)
    missing = expected - seen
    if "copie_scr.sh" in missing:
        problems.append("Missing copie_scr.sh at root. Check for a nested ZIP folder.")
    elif missing:
        problems.append("Missing " + ", ".join(sorted(missing)[:5]) + (" ..." if len(missing) > 5 else ""))
    for message in dict.fromkeys(problems):
        print(f"HOLD  {kind}  {message}")
    if problems:
        return False
    print(f"FILES OK  {kind} matches the release payload.")
    if kind == "installer":
        print("MFi files present and nonempty. Contents, validity and authorization unchecked.")
    return True


def usb(args, release):
    hashes = {}
    for line in (ROOT / "SHA256SUMS").read_text(encoding="ascii").splitlines():
        digest, name = line.split()
        if name in hashes:
            raise ValueError("Ambiguous checksum manifest.")
        hashes[name] = digest
    if args.installer and args.recovery and args.installer.samefile(args.recovery):
        raise ValueError("Use separate installer and recovery roots.")
    with verified_archive(args.downloads, release["full_carplay_release"], hashes) as install, \
            verified_archive(args.downloads, "cic_cpl-recovery.zip", hashes) as recovery:
        if install.read("VERSION").decode().strip() != release["release_url"].split("/")[-1]:
            raise ValueError("Installer VERSION disagrees with the guide.")
        if not (args.installer or args.recovery):
            print("Archives only. Supply --installer or --recovery to inspect prepared media.")
            return True
        print("Confirm FAT32 and the actual volume root separately. Folder contents only.")
        ok = True
        for root, archive, kind, other in ((args.installer, install, "installer", recovery),
                                           (args.recovery, recovery, "recovery", install)):
            if root:
                if root.is_symlink() or not root.is_dir() or getattr(root.lstat(), "st_reparse_tag", 0):
                    raise ValueError(f"Expected a directory for the {kind} root.")
                ok = check_tree(root, archive, kind, other.read("copie_scr.sh")) and ok
        return ok


# Match known messages anywhere in a session. The installer can reboot after an error.
FINDINGS = [
    (r"CPL_INSTALL_STOPPED|CPL_NO_PAYLOAD|CPL_NO_HDD_DIR|NO_HELPER|HELPER_BAD",
     "Installation stopped or missing payload. Preserve the report and check for partial writes."),
    (r"\b(?:CP|VERIFY|FINAL|MV)_FAIL\b|REMOUNT_RW_FAIL|CPL_PLUGIN_WRITE_FAILED|"
     r"CPL_ALT_DIR_FAIL|out of space|no space left|read-only file system",
     "Storage or verification failure. Stop and review recovery before retrying."),
    (r"DSP_PATCH_FAILED|DSP_BLOB_(?:BAD|REJECTED|REMOVED)|unknown DSP image",
     "DSP failure. Check the exact original image size and release files."),
    (r"WARNING no MFI/|MFI Identity missing",
     "No MFi identity detected. Verify the authorized files privately."),
    (r"CPL_PLUGIN_LOW_SPACE_FALLBACK",
     "Installer used the low-space fallback. Check flash space and plugin verification."),
    (r"SWITCH_SET(?:_ONCE)? +aecrec\.(?:on|all)\b",
     "Call recording switch installed. Review privacy settings before any calls."),
    (r"SWITCH_(?:FAILED|REFUSED)|ICON_(?:LABEL_)?FAILED",
     "Settings or icons failed to install. Check the full installer media."),
    (r"CPL_LOGS_NO_DIR|LOG_\w*FAIL|LOG_BACKUP_(?:FULL|NO_DIR)",
     "Log backup incomplete. Check free space and archive older log slots privately."),
    (r"O:noHMI|no HmiMain profile matched|HMI executor not captured|Unsupported Version",
     "HmiMain mismatch or initialization failed. Verify the full firmware profile."),
    (r"LINK_LOST|io-usb not reachable|Restarting USB|ncm out: no completion",
     "USB link dropped or stalled. Preserve logs and review USB recovery while parked."),
    (r"no iPhone (?:on USB|in CarPlay mode)",
     "iPhone undetected. Check the glovebox port and direct data cable."),
    (r"voice: 0x31 (?:refused|given up)|voice connection refused",
     "Voice connection refused. Check SVS and the call-audio troubleshooting section."),
    (r"REMOVE_FAILED|REMOVED_NO_REBOOT_HELPER|NOTHING_CHANGED_NO_REBOOT",
     "Recovery needs review. Check CPLRECOVERY.TXT before assuming removal completed."),
]


def analyze(path):
    if path.suffix.lower() not in (".txt", ".log"):
        raise ValueError("Select an individual text report (.txt or .log).")
    data = read_file(path, 16 * MIB)
    if not data.strip() or b"\0" in data:
        raise ValueError("Expected a nonempty plain-text report.")
    text = data.decode("utf-8", errors="replace")
    recovery = "=== CarPlay recovery / uninstall ==="
    if recovery in text:
        # Recovery appends to the same file across runs.
        text = text.rsplit(recovery, 1)[1]
        print("Reviewing the last recovery session only.")
        completed = re.search(r"^(REMOVED_REBOOTING|ALREADY_CLEAN_NO_REBOOT)\s*\Z", text, re.M)
    else:
        completed = (text.startswith("CarPlay installer ") and
                     re.search(r"^PATCH_OK\b", text, re.M) and
                     re.search(r"^CPL_PLUGIN_(INSTALLED|SAME)\s*$", text, re.M) and
                     re.search(r"^(INSTALLED_REBOOTING|UP_TO_DATE_NO_REBOOT)\s*\Z", text, re.M))
    findings = [message for pattern, message in FINDINGS if re.search(pattern, text, re.I)]
    if findings:
        for message in findings:
            print("REVIEW ", message)
        return False
    if re.search(r"\b(?:\w+_)?(?:FAIL(?:ED|URE)?|ERROR|WARNING)\b", text, re.I):
        print("REVIEW  Unclassified warning or failure. Inspect the report privately.")
        return False
    if not completed:
        print("UNKNOWN  No recognized fault or complete report. Inspect the original privately.")
        return False
    print(f"REPORTED  {completed.group(1)}. Check the full report and actual CIC behavior.")
    return True


def logs(args, _release):
    ok = True
    for index, path in enumerate(args.reports, 1):
        print(f"Report {index}")
        ok = analyze(path) and ok
    return ok


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    fw = commands.add_parser("firmware", help="look up a listed HmiMain and DSP profile")
    fw.add_argument("identifier", nargs="?", help="full HmiMain ID, e.g. B1107-501-1123S")
    fw.add_argument("--family", help="e.g. CIC_L6_1107")
    fw.add_argument("--build", type=int, help="HmiMain build number")
    fw.add_argument("--dsp", type=int, help="original DSP image size in bytes")
    fw.add_argument("--extracted", type=Path, help="folder with HmiMain and dvd_dm642.bin")
    fw.add_argument("--trace", type=Path, help="optional NCS Expert FSW_PSW.TRC")
    fw.set_defaults(run=firmware)
    media = commands.add_parser("usb", help="verify both ZIPs and optionally check clean USB roots")
    media.add_argument("downloads", type=Path, help="directory holding both original ZIPs")
    media.add_argument("--installer", type=Path, help="prepared first-install root")
    media.add_argument("--recovery", type=Path, help="separate recovery root")
    media.set_defaults(run=usb)
    log = commands.add_parser("log", help="summarize installer, recovery or runtime text logs")
    log.add_argument("reports", type=Path, nargs="+")
    log.set_defaults(run=logs)
    args = parser.parse_args(argv)
    try:
        state = json.loads((ROOT / ".github/cic-progress-state.json").read_text(encoding="utf-8"))
        release = state["known_current"]
        print("Guide release", release["release_url"].split("/")[-1])
        return 0 if args.run(args, release) else 1
    except OSError as exc:
        print("Cannot read input. Check paths and permissions.", exc.strerror, file=sys.stderr)
    except (ValueError, KeyError, zipfile.BadZipFile) as exc:
        print("Check failed.", exc, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
