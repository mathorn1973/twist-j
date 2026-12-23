# Public tree privacy checks

`python3 -B tools/check_policy.py` scans new and tracked files, including
`notes/`. It enforces the size limit before decoding the file, checks names
and content, and stops at the first violation. For an inventory, run
`python3 -B tools/check_public_privacy.py --strict` locally. Strict mode
reports historical matches too and returns a failing exit status if any
remain. Keep its report private.

Use relative references for project files. For a reproduction record, use
the operating system, architecture and interpreter version. Review the source
and packaging steps whenever a match occurs in an archive. The reported line
number refers to the text being inspected, possibly a member or its metadata.
Diagnostics suppress the matched text and sensitive filenames.

## What the checks cover

The reader accepts UTF-8 and BOM-marked UTF-16 or UTF-32 text. It checks
local path and host forms, normalized labels and context-dependent names.
Specific names are represented by SHA-256 fingerprints of normalized words.
Keep their source list outside the public repository. Short labels can be
guessed, so never use this mechanism to store credentials or other secrets.
A manual review remains necessary for unknown names, new path forms, encoded
content and non-text material.

ZIP and TAR containers are read in memory. The scanner also reads gzip,
bzip2 and xz streams and recognizes these formats by signature inside
other files. It checks member names and contents, ZIP comments, TAR owner
fields and extended headers, and gzip names and comments. Expansion is
limited to 32 MiB and 1,024 entries per outer file, with at most five
nested levels. A malformed, encrypted, linked, over-budget or unsupported
member blocks acceptance. No archive is unpacked onto the filesystem or run.

## Prior records

The initial inventory binds only specific existing records at the v121 base,
including one previously abandoned record with invalid text encoding. A
binding is SHA-256 over the UTF-8 repository-relative path with forward
slashes, a single zero byte and the complete file bytes. A changed byte or
a new path requires a clean scan. There are no path-prefix exemptions.
Remove the corresponding binding when a record is retired or cleaned.
Do not refresh a digest to admit new content. Sealed records and evidence
bindings follow [POLICY.md](../POLICY.md).

Use `python3 -B -m unittest discover -s tools -p 'test_check_public_privacy.py'`
to run the synthetic fixtures, including negative checks through the actual
policy command. Keep private examples out of new tests and review logs.
