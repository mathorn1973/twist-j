"""Regression tests for the public tree and archive privacy gate."""

import bz2
import gzip
import io
import lzma
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile
import unittest
from unittest.mock import patch
import zipfile

import check_public_privacy as gate


def zipped(data, name="review.md", comment=b""):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(name, data)
        z.comment = comment
    return buf.getvalue()


def tarred(data, name="run.txt"):
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w") as tar:
        entry = tarfile.TarInfo(name)
        entry.size = len(data)
        tar.addfile(entry, io.BytesIO(data))
    return buf.getvalue()


class PublicPrivacyTests(unittest.TestCase):
    path = "notes/example/review.md"
    marker = "ReviewFixture"
    location = "/" + "/".join(["home", marker, "work"])

    def rejected(self, data, path=None):
        error = gate.problem(path or self.path, data)
        self.assertIsNotNone(error)
        self.assertNotIn(self.marker.casefold(), error.casefold())
        return error

    def test_new_name_and_later_lines_are_checked_without_echo(self):
        fake = gate.fingerprint(self.marker.casefold())
        with patch.object(gate, "RESTRICTED", {fake}):
            gate.restricted.cache_clear()
            self.addCleanup(gate.restricted.cache_clear)
            data = ("ordinary\n" + self.marker.upper() + "_run").encode()
            self.assertIn("line 2", self.rejected(data))
            self.rejected(b"ordinary", "notes/" + self.marker + ".md")
            self.rejected(zipped(data))
            self.rejected(zipped(b"ok", name=self.marker + ".md"))
            self.assertIsNone(gate.problem(self.path, b"public"))

    def test_private_paths_addresses_and_hostnames(self):
        posix = self.location
        windows = "Q:" + "\\".join(["", "Users", self.marker, "work"])
        unc = "\\" * 2 + self.marker + "\\" + "share"
        for value in (
            posix, windows, windows.replace("\\", "\\\\"),
            windows.replace("\\", "/"), unc, self.marker + "." + "local",
            "hostname" + "=" + self.marker, ".".join(["192", "168", "2", "3"]),
            "/" + "/".join(["mnt", self.marker]), "file://" + posix,
        ):
            with self.subTest(value=value):
                self.rejected(value.encode())
                self.rejected(value.encode("utf-16"))

    def test_clean_formulae_and_external_urls_pass(self):
        for value in (
            r"\(f:\mathbb Z\times G\)", r"\begin{pmatrix}u\\v\end{pmatrix}",
            r"\{\lambda z:\lambda\in K\}", r"x\\\bar\xi", r"\varphi\\-\varphi",
            "https://example.org/users/author", "witness.local(x)", "A.local-map",
            "x86_64 Ubuntu 24.04", "aarch64", "canon/CANON.md",
        ):
            with self.subTest(value=value):
                self.assertIsNone(gate.problem(self.path, value.encode()))

    def test_archives_in_notes_include_names_comments_and_nested_members(self):
        raw = self.location.encode()
        for payload in (
            zipped(raw), zipped(b"ok", self.location), zipped(b"ok", comment=raw),
            tarred(raw), tarred(b"ok", self.location), zipped(tarred(zipped(raw))),
            gzip.compress(raw), bz2.compress(raw), lzma.compress(raw),
        ):
            with self.subTest(length=len(payload)):
                self.assertIn("local path", self.rejected(payload))
        self.assertIsNone(gate.problem("notes/pack.tar.gz", gzip.compress(tarred(b"ok"))))
        self.assertIsNone(gate.problem("notes/pack.zip", zipped(tarred(b"ok"))))

    def test_unsupported_or_broken_content_is_closed(self):
        for name, data in (
            ("bad.zip", b"not a zip"), ("bad.tar", b"broken"),
            ("bad.gz", b"bad"), ("bad.xz", b"bad"), ("bad.bz2", b"bad"),
            ("bad.txt", b"\xff"), ("test.7z", b"ok"), ("file", b"\0abc"),
            ("bad.txt", gzip.compress(b"ok") + gzip.compress(b"other")),
        ):
            with self.subTest(name=name):
                self.rejected(data, "notes/" + name)

    def test_encrypted_and_link_members_are_closed(self):
        data = bytearray(zipped(b"ok"))
        data[6] |= 1
        data[data.index(b"PK\x01\x02") + 8] |= 1
        self.rejected(bytes(data))
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as z:
            link = zipfile.ZipInfo("link")
            link.external_attr = 0o120777 << 16
            z.writestr(link, "target")
        self.rejected(buf.getvalue())

    def test_expansion_member_count_and_recursion_limits_are_shared(self):
        archive = zipped(zipped(b"x" * 256))
        with patch.object(gate, "MAX_DEPTH", 1):
            self.assertIn("nesting", self.rejected(archive))
        for budget in (gate.Budget(left=200), gate.Budget(entries=1)):
            with self.assertRaises(gate.PrivacyError):
                gate.inspect_bytes("x.zip", archive, 0, budget)
        for compress in (gzip.compress, bz2.compress, lzma.compress):
            with self.assertRaises(gate.PrivacyError):
                gate.inspect_bytes("x", compress(b"x" * 200), 0, gate.Budget(left=100))

    def test_waiver_binds_whole_path_and_bytes_and_strict_reports_it(self):
        dat = zipped(self.location.encode())
        key = gate.record_id(self.path, dat)
        with patch.object(gate, "EXISTING", {key}):
            self.assertIsNone(gate.problem(self.path, dat))
            self.assertIsNotNone(gate.problem(self.path, dat, strict=True))
            self.rejected(dat, "notes/copy.zip")
            self.rejected(dat + b"\n")
            self.rejected(self.location.encode())

    def test_policy_command_blocks_tracked_and_untracked_notes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            (root / "notes").mkdir()
            (root / "tools").mkdir()
            for module in ("check_policy", "check_public_privacy", "probe_records",
                           "policy_file_rules"):
                shutil.copyfile(gate.ROOT / "tools" / (module + ".py"),
                                root / "tools" / (module + ".py"))
            # The real policy command must stop here before reading any ledgers.
            path = root / "notes" / "review.md"
            for tracked in (False, True):
                path.write_bytes(zipped(self.location.encode()) if tracked
                                 else self.location.encode())
                if tracked:
                    subprocess.run(["git", "add", "--", "notes/review.md"],
                                   cwd=root, check=True)
                result = subprocess.run(
                    [sys.executable, "-B", "tools/check_policy.py"],
                    cwd=root, capture_output=True, text=True,
                )
                self.assertEqual(result.returncode, 1)
                self.assertEqual(result.stderr, "")
                self.assertIn("FAIL: public privacy: notes/review.md: local path", result.stdout)
                self.assertNotIn(self.marker, result.stdout)

    def test_file_limit_is_applied_before_decoding(self):
        with patch.object(gate, "MAX_FILE", 16):
            self.assertIn("5 MiB", self.rejected(b"X" * 17))

    def test_malformed_input_cannot_disclose_text(self):
        payload = self.location.encode() + b"\xff"
        self.assertIn("invalid text encoding", self.rejected(payload))
        self.rejected(zipped(payload))

    def test_legacy_guards_use_substrings(self):
        digest = gate.fingerprint(self.marker.casefold())
        terms = ((len(self.marker), digest),)
        self.assertTrue(gate.contains_term("prefix" + self.marker + "suffix", terms))
        self.assertFalse(gate.contains_term("ordinary", terms))


if __name__ == "__main__":
    unittest.main()
