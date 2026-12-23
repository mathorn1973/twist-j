#!/usr/bin/env python3
"""Inspect public text and archives locally, without extracting or logging contents."""

from __future__ import annotations

import argparse
import bz2
from dataclasses import dataclass
from functools import lru_cache
import hashlib
import io
import lzma
from pathlib import Path
import re
import stat
import subprocess
import tarfile
import unicodedata
import zipfile
import zlib


ROOT = Path(__file__).resolve().parents[1]
MAX_FILE = 5 * 1024 * 1024
MAX_EXPANDED = 32 * 1024 * 1024
MAX_MEMBERS = 1024
MAX_DEPTH = 5

# SHA-256 of normalized tokens. Keep source spellings out of this tree and
# CI output. This avoids publishing a readable list, but is no secret store.
RESTRICTED = {
    "094fbbc949203f3aefd570029b15dc91c1eff906b53393c68416f0732599c126",
    "0f0b7f1da04e57e46a22b1464a9b84135f75ea5d381f379593da461a420f433f",
    "19410466520004de46e8079a9626a042b348533b664a9476c1feb09390ab98e6",
    "69abaec3d4243aa39755b273f5fe713736eba8cb6c937111698b8fb596aee137",
    "72246b01d206f2e02acd770273934722c92bbf7bbbf4403e462cb7d7ecde76b1",
    "7d199479b7179549d54f2301a13431d57556434fe6d631853dc6522b8f3b350e",
    "9203bab3cf79def4a0b57565a4477a699a724a490bb6d05d2f6ff712707fa834",
    "9535deb12f7d4b83a1fc6d16b33b16394e2391d49b75ee89e9fda4ae9e9575f5",
    "9af0cb2367faacda0087f830d3f8300ba0de8885fb3d6035dbb2253625f649d2",
    "9e66f4e18bf7b0f115948dc379519c6162b1a3fa15f80f919716ce93d115a20b",
    "a29b0d7449199a425fd4942f98d772f30e5d2be0d85ceca115fbf17549c6a108",
    "a7eba58be7b2c5d88cdc1e8a61b6a075801b046dd66eae73a8302c142e260a4a",
    "ab811996cd311d9572634ccde116addce0631d9c122ca89cae6c3b2b055c45fe",
    "b84b0faf393e0c0ca2f76a6095fad0d7e7a0a127b5e9cd5c43b0727d7fef6c19",
    "c68ffcaad8c441b44209db5c2a75d3a6dc23ea19adc5d5fc7c6c4d862e29ef6f",
    "da0daaba4b156961c049ab4b85b6d0bcba2872200b7dedb4aa77f9208c601444",
}
CONTEXT_ONLY = {
    "43385991f0be5fed6db7fb640c5f510d41bcaac6ecca6c842a0c2a2d2d2bf510",
    "7152e6ec048e24fadb1076257daa655ab198bc310e44f5531b5a02e544613d49",
    "af871e69c0ac391290413f36b5bc9cce0ca47a92c3671088ca0ac5226a8f1e54",
    "fc613b4dfd6736a7bd268c8a0e74ed0d1c04a959f59dd74ef2874983fd443fc9",
}
# Preserve the earlier substring guards on platform records and Canon text.
PLATFORM_TERMS = (
    (3, "094fbbc949203f3aefd570029b15dc91c1eff906b53393c68416f0732599c126"),
    (7, "69abaec3d4243aa39755b273f5fe713736eba8cb6c937111698b8fb596aee137"),
)
CANON_TERMS = (
    (5, "9371bbc96eeb469f3cd0ff011ebd44e68af0586e6ed668af548b9079a2db66e2"),
    (7, "69abaec3d4243aa39755b273f5fe713736eba8cb6c937111698b8fb596aee137"),
)
# Exact pre-existing path + NUL + contents, pending separate custody review.
# No directory, extension, moved copy or edited file inherits a waiver.
EXISTING = {
    "01a4f8db257a647568a9d886ad3f062ce729491491c38c06fe578eafad47c639",
    "0423ccd29c654cad8c1b5620312d668b822e7e05b09785886a9cccfcbd469fc4",
    "1fba7aa8d3cf976e249db2964df1ef1450cf4b0e18b7d163948d9dc04eb7139e",
    "2a1daee7d0bba907e7758372198b4b2978e0aeb7887df75b61611ab48ab77768",
    "2c9b862d1ce585be75ad8c6942037e0e2008f2775cf3b6d8f01b6cc9b5571618",
    "34aa7321ca673f7ce5821c7fc1efaff4c6c9c4248cece20ba61225647e93277c",
    "41c64d80046c67cdc12d4328087427fbe86225891960e8e214acc5e6ec457b14",
    "461180eabf5d84da25781285072ae9de08aae5774ceac3dade85e9954ad19e98",
    "580168d4eb4a072a7c81c08257e46823cf774aeb36240cc73014ce06e487d0bb",
    "6132491d4513d3c77ac87b73ab2a961a2da258a6260a7f27f3e02423639e3305",
    "646b8f99c9002dfe017b9658ed8cef3c952b9b14045b8420d0eea60d88736a06",
    "75e3e86c1166f8e6f285c8a4e0b709a63c639471da112651e71a55471433e422",
    "7756cd50e6c637b1948cf42d90f05799f933d174d31f34c53f777e31ebc6f2b0",
    "7ae24c3b5b523d279f3aecf914490976147bf2c2ac7ba6b0affe21d08bafc3a8",
    "7b2e4c34095704647023ec0baa64ff59652806635b7a301dc31677daa369cef5",
    "7c80cb624fc199b7a9b56d69d6c3288fa021803430199bd76d8b867b268ac0a0",
    "816c5622dc7299a158edf71841c1e7816313996bd61230e3203e590867a1ce20",
    "8989b57616ac1100e71fb2e323fdc2a6724d3a3edd8a1919447af9446bbd3922",
    "8df782b71fef5851ef05796b83598303ead686e0e9a9e157cc7e6a3f1d1e09cb",
    "8e968b014224b46d28e28380574f0a38b49213985e0931e38f21f14d820f00b7",
    "91f6a34e327a8d0969499f1ec430f2f0debc596311cda4ce1001ef438fdd158d",
    "9add61ecb746ef4837cc903fe6dd3221f672e0e9fa8c8a558c5591290857fb5a",
    "a45eb05edd650f895c64dad755ea6ea9229bb346499deba3dbc433d11d5c7eb3",
    "a60dc6963561a9c30103a5cf0d1abedb1bbc4a3817ecd95a5bbd7861c0374f81",
    "a629284614bab65aa693b48e6cd0a04a373d5295b43d24ba97d26eee6933f458",
    "a6b3b4f4c11382082d1404745c81a4788495c03bb2c2c46ac9aa6a06dffe9a9f",
    "b0d8184adb3c1972614583674e798801a75c92124ce7730b570a183bc1cff9cd",
    "c182e3a68e865819425920183570b440287a15e725a741bcc5cdee4f9478f92d",
    "cba61f554381d0f106e396e83b482776c299fb50bc50191ca3a9bf2ecdc86cf0",
    "d79df763b34d669af170b6a294646e8ee60665ff58c89502c399a533bbefc64b",
    "e5a5a40b83b044917d5f37850429d8dc1f378e9de139a18c0062025bf89f5900",
    "e783ad89fd4e34f36abe989a04c8e842b671a8b56255253188b6bb467ec678e6",
    "f682f8d6731e53b5bb69f576a1e46167bf713573c804742d6908db1283885909",
    "f9d87a9edf91eb516e2509f52ee079cc54a82aba7d838d13e0d3edabd5a79e81",
}

PART = re.compile(r"[^\W_]{3,}")
HYPHENATED = re.compile(r"(?<![a-z0-9])[a-z0-9]{1,32}(?:-[a-z0-9]{1,32})+")
CONTEXT = re.compile(
    r"\b(?:node|host|hostname|machine|server|runner|workstation|device|ssh|scp|fleet)"
    r"[\s:=\x60'\"]{1,10}([\w-]+)"
)
# A path must start at a boundary. Avoid URL path components and the common
# mathematical notation for a map followed by a typesetting command.
PATH = re.compile(
    r"(?<![\w.-])/(?:home|users|root|mnt|media|volumes|run/user)/[^\s/]"
    r"|(?<![\w.-])[a-z]:/[^/\s]"
    r"|(?<![\w.-])[a-z]:\\{1,2}(?!math(?:bb|cal|frak|rm)\b|lambda\\in\b)"
    r"[\w.][\w. -]{0,99}\\[\w.]"
    r"|(?<![\w\\])(?:\\{2}|\\{4})[a-z0-9][\w.-]+\\{1,2}[\w.$-]"
    r"|~/(?:desktop|documents|projects|work)/"
)
HOST = re.compile(
    r"(?<![\w.-])[a-z0-9][a-z0-9-]{1,62}\.(?:local|lan|internal|home\.arpa|ts\.net)"
    r"(?![\w.-]|\()"
    r"|(?<![\w.])(?:10\.\d{1,3}|192\.168|172\.(?:1[6-9]|2\d|3[01]))"
    r"\.\d{1,3}\.\d{1,3}(?![\w.])"
    r"|\b(?:hostname|computername|host_name)[\"']?\s*[:=]\s*[\x60'\"]?[a-z0-9][a-z0-9.-]+"
)
HOST_HINTS = (".local", ".lan", ".internal", ".home.arpa", ".ts.net",
              "10.", "192.168.", "172.", "hostname", "computername", "host_name")


def fingerprint(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


@lru_cache(maxsize=16384)
def restricted(word: str) -> bool:
    return fingerprint(word) in RESTRICTED


def contains_term(text: str, terms: tuple[tuple[int, str], ...]) -> bool:
    lower = text.lower()
    for size, digest in terms:
        for i in range(len(lower) - size + 1):
            if fingerprint(lower[i:i + size]) == digest:
                return True
    return False


def private_platform(text: str) -> bool:
    return contains_term(text.replace("ı", "i").replace("İ", "i").replace("ſ", "s"), PLATFORM_TERMS)


def private_canon(text: str) -> bool:
    return contains_term(text, CANON_TERMS)


def check_text(value: str) -> None:
    text = unicodedata.normalize("NFKC", value).casefold()
    text = text.replace(r"\/", "/")
    if "/" in text or "\\" in text:
        match = PATH.search(text)
        if match:
            raise PrivacyError("local path", text.count("\n", 0, match.start()) + 1)
    if any(hint in text for hint in HOST_HINTS):
        match = HOST.search(text)
        if match:
            raise PrivacyError("private host", text.count("\n", 0, match.start()) + 1)
    for match in CONTEXT.finditer(text):
        if fingerprint(match[1]) in CONTEXT_ONLY:
            raise PrivacyError("private label", text.count("\n", 0, match.start()) + 1)
    for pattern in (PART, HYPHENATED):
        if pattern is HYPHENATED and "-" not in text:
            continue
        for match in pattern.finditer(text):
            if restricted(match[0]):
                raise PrivacyError("private label", text.count("\n", 0, match.start()) + 1)


class PrivacyError(ValueError):
    """Diagnostics carry only a public category and optional line number."""

    def __init__(self, kind: str, line: int | None = None):
        self.kind = kind
        self.line = line
        super().__init__(kind + (f" on line {line}" if line else ""))


@dataclass
class Budget:
    left: int = MAX_EXPANDED
    entries: int = MAX_MEMBERS

    def member(self, size: int) -> None:
        self.entries -= 1
        if self.entries < 0 or size < 0 or size > self.left:
            raise PrivacyError("archive limit")

    def read(self, stream) -> bytes:
        data = stream.read(self.left + 1)
        self.left -= len(data)
        if self.left < 0:
            raise PrivacyError("archive limit")
        return data


def decode(data: bytes) -> str:
    if data.startswith((b"\xff\xfe\x00\x00", b"\x00\x00\xfe\xff")):
        codec = "utf-32"
    elif data.startswith((b"\xff\xfe", b"\xfe\xff")):
        codec = "utf-16"
    else:
        codec = "utf-8-sig"
    text = data.decode(codec)
    if "\0" in text:
        raise PrivacyError("unreadable binary")
    return text


def inspect_zip(data: bytes, depth: int, budget: Budget) -> None:
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        check_text(decode(archive.comment))
        for entry in archive.infolist():
            budget.member(entry.file_size)
            check_text(entry.orig_filename)
            check_text(decode(entry.comment))
            if (entry.compress_type not in (zipfile.ZIP_DEFLATED, zipfile.ZIP_STORED, zipfile.ZIP_BZIP2)
                    or entry.flag_bits & 1 or stat.S_ISLNK(entry.external_attr >> 16)
                    or "\0" in entry.orig_filename):
                raise PrivacyError("unsupported zip member")
            if entry.is_dir() and not entry.file_size:
                continue
            with archive.open(entry) as f:
                child = budget.read(f)
            if len(child) != entry.file_size:
                raise PrivacyError("invalid zip member")
            inspect_bytes(entry.filename, child, depth + 1, budget)


def inspect_tar(data: bytes, depth: int, budget: Budget) -> None:
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:") as archive:
        for entry in archive:
            budget.member(entry.size)
            for value in (entry.name, entry.uname, entry.gname, *entry.pax_headers.values()):
                check_text(value)
            if entry.isdir() and not entry.size:
                continue
            if not entry.isfile() or entry.sparse is not None:
                raise PrivacyError("unsupported tar member")
            with archive.extractfile(entry) as f:
                inspect_bytes(entry.name, budget.read(f), depth + 1, budget)


def decompress(data: bytes, kind: str, budget: Budget) -> bytes:
    budget.member(0)
    if kind == "gzip":
        # Read optional original name and comment as well as the payload.
        flags, pos = data[3], 10
        if flags & 4:
            pos += 2 + int.from_bytes(data[pos:pos + 2], "little")
        for flag in (8, 16):
            if flags & flag:
                end = data.index(b"\0", pos)
                check_text(data[pos:end].decode("latin-1"))
                pos = end + 1
        decoder = zlib.decompressobj(16 + zlib.MAX_WBITS)
    elif kind == "bzip2":
        decoder = bz2.BZ2Decompressor()
    else:
        decoder = lzma.LZMADecompressor(memlimit=64 * 1024 * 1024)
    child = decoder.decompress(data, budget.left + 1)
    budget.left -= len(child)
    if budget.left < 0:
        raise PrivacyError("archive limit")
    if not decoder.eof or decoder.unused_data:
        raise PrivacyError("incomplete or concatenated stream")
    return child


STREAMS = (
    ("gzip", b"\x1f\x8b", (".gz", ".tgz")),
    ("bzip2", b"BZh", (".bz2", ".tbz", ".tbz2")),
    ("xz", b"\xfd7zXZ\0", (".xz", ".txz")),
)


def inspect_bytes(name: str, data: bytes, depth: int, budget: Budget) -> None:
    if depth > MAX_DEPTH:
        raise PrivacyError("archive nesting limit")
    lowered = name.casefold()
    if (data.startswith(b"PK\x03\x04") or lowered.endswith((".zip", ".jar", ".whl"))
            or zipfile.is_zipfile(io.BytesIO(data))):
        inspect_zip(data, depth, budget)
        return
    for kind, magic, suffixes in STREAMS:
        if data.startswith(magic) or lowered.endswith(suffixes):
            inner = lowered.rsplit(".", 1)[0] if "." in lowered else ""
            if lowered.endswith(suffixes[1:]):
                inner += ".tar"
            inspect_bytes(inner, decompress(data, kind, budget), depth + 1, budget)
            return
    if data[257:262] == b"ustar" or lowered.endswith(".tar"):
        inspect_tar(data, depth, budget)
        return
    if lowered.endswith((".7z", ".rar", ".zst", ".lz4", ".lz", ".cab", ".iso")):
        raise PrivacyError("unsupported archive")
    check_text(decode(data))


def record_id(relative: str, data: bytes) -> str:
    return hashlib.sha256(relative.encode("utf-8") + b"\0" + data).hexdigest()


def problem(relative: str, data: bytes, *, strict: bool = False) -> str | None:
    try:
        check_text(relative)
    except PrivacyError:
        # Never echo an offending filename.
        return f"private filename (path digest {fingerprint(relative)[:16]})"
    if len(data) > MAX_FILE:
        return f"{relative}: file exceeds 5 MiB"
    try:
        inspect_bytes(relative, data, 0, Budget())
    except PrivacyError as error:
        if not strict and record_id(relative, data) in EXISTING:
            return None
        return f"{relative}: {error}"
    except UnicodeDecodeError:
        if not strict and record_id(relative, data) in EXISTING:
            return None
        return f"{relative}: invalid text encoding"
    except (OSError, EOFError, IndexError, RuntimeError, ValueError,
            tarfile.TarError, zipfile.BadZipFile, lzma.LZMAError, zlib.error):
        return f"{relative}: unreadable text or archive"
    return None


def file_problem(path: Path, relative: str, *, strict: bool = False) -> str | None:
    if path.is_symlink() or not path.is_file():
        return f"unsupported file (path digest {fingerprint(relative)[:16]})"
    with path.open("rb") as handle:
        return problem(relative, handle.read(MAX_FILE + 1), strict=strict)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--strict", action="store_true", help="also report historical matches")
    args = parser.parse_args()
    files = subprocess.check_output(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"], cwd=ROOT
    ).decode("utf-8").split("\0")
    count = issues = 0
    for relative in files:
        if not relative:
            continue
        count += 1
        issue = file_problem(ROOT / relative, relative, strict=args.strict)
        if issue:
            print("FAIL:", issue)
            issues += 1
    if issues:
        raise SystemExit(f"PUBLIC PRIVACY FAIL files={issues}")
    print(f"PUBLIC PRIVACY PASS files={count}")


if __name__ == "__main__":
    main()
