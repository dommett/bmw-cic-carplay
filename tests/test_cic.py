"""Offline CLI tests. Fixtures are synthetic and live in temporary directories."""

import hashlib
import io
import json
import tempfile
import unittest
import zipfile
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

import cic


class Checks(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def invoke(self, expected, *args):
        output = io.StringIO()
        with redirect_stdout(output), redirect_stderr(output):
            actual = cic.main(list(map(str, args)))
        self.assertEqual(actual, expected, output.getvalue())
        return output.getvalue()


class FirmwareTests(Checks):
    fields = ("B1107-501-1121A", "--family", "CIC_L6_1107", "--build", 11, "--dsp", 2363004)

    def test_guide_and_state_consistent(self):
        state = json.loads((cic.ROOT / ".github/cic-progress-state.json").read_text())
        release = state["known_current"]
        self.assertEqual(len(cic.profiles(release)), release["source_supported_hmimain_profiles"])
        with self.assertRaises(ValueError):
            cic.profiles(dict(release, source_supported_hmimain_profiles=0))

    def test_ambiguous_or_incomplete(self):
        self.assertEqual(self.invoke(1, "firmware", self.fields[0]).count("Listed"), 2)
        self.invoke(1, "firmware", *self.fields[:-2])
        self.invoke(1, "firmware", "CIC.C1A")
        self.invoke(1, "firmware", "B1107-501-1121")

    def test_mismatches_and_match(self):
        self.invoke(0, "firmware", *self.fields)
        for index, bad in ((2, "CIC_L5_1107"), (4, 12), (6, 2363005)):
            with self.subTest(index=index):
                fields = list(self.fields)
                fields[index] = bad
                self.invoke(1, "firmware", *fields)

    def test_known_caveats(self):
        for identifier, family, number, size in (
            ("B1003-500-0947B", "CIC_L6_Release", 51, 2026684),
            ("B1107-501-1123Q", "CIC_L6_1107", 41, 2363004),
        ):
            result = self.invoke(1, "firmware", identifier, "--family", family,
                                 "--build", number, "--dsp", size)
            self.assertIn("REVIEW", result)

    def test_extracted_pair(self):
        hmi = self.root / "HmiMain"
        hmi.write_bytes(b"\x00CIC_L6_1107_Release B1107-501-1121A Build 11 - Rev:0\x00")
        with (self.root / "dvd_dm642.bin").open("wb") as stream:
            stream.truncate(2363004)
        self.invoke(0, "firmware", "--extracted", self.root)
        self.invoke(2, "firmware", "--extracted", self.root, *self.fields)
        hmi.write_bytes(hmi.read_bytes() + b"CIC_L5_1107 B1107-501-1121A Build 12")
        self.invoke(2, "firmware", "--extracted", self.root)

    def test_trace_conflicts_and_privacy(self):
        path = self.root / "FSW_PSW.TRC"
        for values, code in (("aktiv", 0), ("nicht_aktiv", 1),
                             ("aktiv\nREMOTE_HMI\nnicht_aktiv", 1), ("", 1)):
            path.write_text("SVS\n  aktiv\nMIC_OVER_MOST\n private\nREMOTE_HMI\n  " + values)
            result = self.invoke(code, "firmware", *self.fields, "--trace", path)
            self.assertNotIn("private", result)


class UsbTests(Checks):
    def setUp(self):
        super().setUp()
        self.install = self.root / "install"
        self.recovery = self.root / "recovery"
        self.args = ("usb", self.root, "--installer", self.install, "--recovery", self.recovery)
        self.installer_zip = self.root / "test.zip"
        self.recovery_zip = self.root / "cic_cpl-recovery.zip"
        current = {"release_url": "example/2026.12.15", "full_carplay_release": "test.zip"}
        (self.root / ".github").mkdir()
        (self.root / ".github/cic-progress-state.json").write_text(json.dumps({"known_current": current}))
        releases = [
            (self.installer_zip, self.install, {"copie_scr.sh": b"install", "VERSION": b"2026.12.15\n",
                                                "CPL/app": b"payload", "CPLSET/logs.on": b"1"}),
            (self.recovery_zip, self.recovery, {"copie_scr.sh": b"recovery script", "LICENSE": b"test"}),
        ]
        manifest = []
        for archive, folder, files in releases:
            with zipfile.ZipFile(archive, "w") as z:
                for name, content in files.items():
                    z.writestr(name, content)
                    target = folder / name
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(content)
            manifest.append(hashlib.sha256(archive.read_bytes()).hexdigest() + "  " + archive.name)
        (self.root / "SHA256SUMS").write_text("\n".join(manifest))
        (self.install / "MFI").mkdir()
        for name in cic.IDENTITY:
            (self.install / name).write_bytes(b"placeholder")
        override = patch.object(cic, "ROOT", self.root)
        override.start()
        self.addCleanup(override.stop)

    def test_clean_archives_and_media(self):
        self.assertIn("Archives only", self.invoke(0, "usb", self.root))
        (self.recovery / "LICENSE").unlink()
        (self.install / ".DS_Store").touch()
        original = Path.open

        def no_identity_reads(path, *args, **kwargs):
            self.assertNotEqual(path.parent.name, "MFI")
            return original(path, *args, **kwargs)

        with patch.object(Path, "open", no_identity_reads):
            self.assertEqual(self.invoke(0, *self.args).count("FILES OK"), 2)

    def test_bad_zip_is_rejected_before_opening(self):
        self.installer_zip.write_bytes(b"untrusted")
        with patch.object(zipfile, "ZipFile", side_effect=AssertionError):
            self.assertIn("SHA-256", self.invoke(2, *self.args))

    def test_wrong_recovery_zip_or_missing(self):
        self.recovery_zip.write_bytes(b"older release")
        self.invoke(2, *self.args)
        self.recovery_zip.unlink()
        self.invoke(2, *self.args)

    def test_swapped_scripts_and_reused_root(self):
        (self.install / "copie_scr.sh").write_bytes((self.recovery / "copie_scr.sh").read_bytes())
        self.assertIn("swapped", self.invoke(1, *self.args))
        self.invoke(2, *self.args[:-1], self.install)

    def test_missing_and_changed(self):
        (self.install / "CPL/app").write_bytes(b"changed")
        self.assertIn("Changed CPL/app", self.invoke(1, *self.args))
        (self.install / "copie_scr.sh").unlink()
        self.assertIn("nested", self.invoke(1, *self.args))

    def test_unexpected_switch(self):
        (self.install / "CPLSET/aecrec.all").touch()
        self.assertIn("recording", self.invoke(1, *self.args))

    def test_identity_missing_or_empty(self):
        key = self.install / "MFI/identity.pk8"
        key.write_bytes(b"")
        self.assertIn("Empty", self.invoke(1, *self.args))
        key.unlink()
        self.assertIn("Missing MFI", self.invoke(1, *self.args))

    def test_link_is_rejected(self):
        key = self.install / "MFI/identity.pk8"
        key.unlink()
        try:
            key.symlink_to(self.root / "SHA256SUMS")
        except OSError:
            self.skipTest("Symlinks unavailable on this system")
        self.assertIn("link", self.invoke(1, *self.args))


class LogTests(Checks):
    clean = "CarPlay installer 2026.12.15\nPATCH_OK /tmp/test\nCPL_PLUGIN_SAME\nUP_TO_DATE_NO_REBOOT\n"

    def test_error_beats_completion(self):
        report = self.root / "CPLINSTALL.TXT"
        report.write_text(self.clean)
        self.invoke(0, "log", report)
        report.write_text(self.clean.replace("UP_TO_DATE_NO_REBOOT", "INSTALLED_REBOOTING")
                          .replace("CPL_PLUGIN_SAME", "CPL_PLUGIN_INSTALLED"))
        self.invoke(0, "log", report)
        for error in ("CPL_INSTALL_STOPPED", "VERIFY_FAIL", "DSP_BLOB_REJECTED",
                      "CPL_PLUGIN_LOW_SPACE_FALLBACK", "SWITCH_SET_ONCE aecrec.on",
                      "WARNING no MFI/", "CPL_PLUGIN_WRITE_FAILED", "UNKNOWN_FAILED"):
            report.write_text(self.clean.replace("PATCH_OK", error + "\nPATCH_OK"))
            self.assertIn("REVIEW", self.invoke(1, "log", report))

    def test_incomplete_or_binary(self):
        report = self.root / "CPLINSTALL.TXT"
        for text in ("INSTALLED_REBOOTING", "unknown", self.clean.split("UP_TO_DATE")[0]):
            report.write_text(text)
            self.assertIn("UNKNOWN", self.invoke(1, "log", report))
        report.write_bytes(b"\x00\x01")
        self.invoke(2, "log", report)

    def test_runtime_no_raw_output(self):
        report = self.root / "cicplay.log"
        report.write_text("private LINK_LOST\nvoice: 0x31 refused\nno iPhone on USB\nO:noHMI")
        result = self.invoke(1, "log", report)
        self.assertEqual(result.count("REVIEW"), 4)
        self.assertNotIn("private", result)

    def test_latest_recovery_and_multiple_reports(self):
        report = self.root / "CPLRECOVERY.TXT"
        header = "=== CarPlay recovery / uninstall ===\n"
        report.write_text(header + "REMOVE_FAILED\n" + header + "ALREADY_CLEAN_NO_REBOOT\n")
        self.invoke(0, "log", report)
        other = self.root / "runtime.log"
        other.write_text("LINK_LOST")
        self.invoke(1, "log", other, report)
        report.write_text(header + "HDD_DIR_REMOVE_FAILED\nREMOVED_REBOOTING\n")
        self.invoke(1, "log", report)


if __name__ == "__main__":
    unittest.main()
