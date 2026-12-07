# Exact stdout custody

Status: NON-CANONICAL / NO AUTHORITY. This is an archival record, not a new
scientific run or a change to any frozen source, input, gate, or horizon.

## Primary storage layout deviation

The frozen PREREG.md calls the primary exact stdout `EXPECTED.txt`. The
completed primary stream contains 6,633,654 bytes and exceeds POLICY.md's
5 MiB per-file limit. It is therefore stored as two consecutive, line-aligned
text parts. The logical name remains `EXPECTED.txt`, but no tracked file of
that name is represented as the complete stdout or used as a pointer.

This is an explicit post-run storage-only layout deviation from the named
single-file deliverable. It does not retroactively amend the preregistration.
No bytes are removed, reordered, reformatted, substituted, or recomputed.
Both parts are below the existing per-file limit. The manifest gives their
order, line ranges, byte counts and SHA-256 digests, together with the complete
stream's byte count and SHA-256, source version and license.

From this directory, exact reconstruction outside the repository is:

```sh
cat EXPECTED.part-0001.txt EXPECTED.part-0002.txt > /tmp/h3-common-start-EXPECTED.txt
sha256sum /tmp/h3-common-start-EXPECTED.txt
wc -c /tmp/h3-common-start-EXPECTED.txt
```

Expected complete SHA-256:
`ca5d289e41ac5db352daa43c551144439a0b0fe3faef0ad0c7922a4f24115904`.
Expected complete byte count: `6633654`.

The alternate's exact stdout retains the preregistered name `BREAK.txt`:
4,252,016 bytes, within the existing limit. RUN.md and RUN-RECEIPTS.json record
all four completed executions, both direct architectural byte comparisons
and custody checks. All passed; every scientific stderr was empty.
The files in this note are unregistered incubation evidence. Ordinary
repository CI does not run these scientific programs or promote their status.
