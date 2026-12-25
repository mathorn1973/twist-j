# Run record

Status: NON-CANONICAL candidate-C finite audit. Date: 2026-12-25.
Not a formal public probe or a two-architecture science gate.

## Pins

PREREG.md was committed and pushed before either script existed:

```text
prereg pin: 7cc3e068a5f10681cfb03585d98e735f66dc90b3
```

Both scripts were committed and pushed before either was executed on the
frozen domains. Public readback of all three files from GitHub at the
script pin matched the local SHA-256 values below.

```text
script pin: d5a5642a38849adb5bca6dbb1e5baaac5287974b
branch: claude/beautiful-mendel-d05b9a
platform: Ubuntu 24.04.5 LTS
architecture: x86_64
python: CPython 3.12.3
```

```text
54e63487fbbd0db84942a6360e9977d639a3ac194d49486e23b7569ea1b73e72  PREREG.md
3e8c7e7bdef8827323e8484a6481b8c2d64e111ddc27c20fd27950790f68578c  verify.py
28850794c1c8109f04acefab9e5b2aa2bafb70b08672290265afff36e6b7c04b  break.py
```

## First exact executions

From the repository root, on a clean tracked tree at the script pin, each
command ran separately under `env -i` with PATH=/usr/bin:/bin,
LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1:

```sh
python3.12 notes/C-J-UNIT-DISTANCE-TOWER-N/verify.py
python3.12 notes/C-J-UNIT-DISTANCE-TOWER-N/break.py
```

| Script | Exit | stdout bytes | stderr bytes | Wall time |
| --- | --- | --- | --- | --- |
| verify.py | 0 | 7003 | 0 | about 6 s |
| break.py | 0 | 7003 | 0 | about 5 s |

The two stdout byte strings were compared with `cmp` and were identical.
Their common output is EXPECTED.txt:

```text
sha256: 20b12845a8787103b98e80e6da94da1cc41a233dc71fa57b142d9ce67fcf610a
bytes: 7003
```

The failures list is empty. No programming failure occurred.

## Repository-runner replay

The repository reproduce function was called as in
C-J-EUCLIDEAN-COLOR-BOUNDARY-N:

```sh
python3 -c 'from pathlib import Path; from tools.check_reproduce import reproduce; reproduce(Path("notes/C-J-UNIT-DISTANCE-TOWER-N").resolve())'
```

Its first call stopped before execution with "lacks README.md", because
README.md had not yet been written. That is a layout precondition, not a
scientific result. The replay after README.md was added is recorded
below.

After README.md was added, the same call under the default python3,
CPython 3.13.18, printed:

```text
REPRODUCE PASS C-J-UNIT-DISTANCE-TOWER-N 3e8c7e7bdef8827323e8484a6481b8c2d64e111ddc27c20fd27950790f68578c 20b12845a8787103b98e80e6da94da1cc41a233dc71fa57b142d9ce67fcf610a
```

This matches verify.py at the pin and EXPECTED.txt byte for byte under a
second CPython minor version on the same architecture. It is
reproduction, not a second architecture.

## Executions before the pin, disclosed

* In the conversation that opened the lane, before PREREG.md, the session
  computed N(2+j)=11 and the norm-one identity of (2+j)/(2+j^4). PREREG.md
  records this exposure.
* The helper that wrote verify.py ran unit tests only on inputs outside
  the frozen domains: D=41, 61, 82 and 123; the primes 211, 241, 251, 271
  and 401; the windows (2,1), (3,1), (1/10,41), (1/7,41), (11/41,41) and
  (11/82,41); F5 code with T={3,7,19,23} and p=29; F6 with
  (r,p)=(30,7), (6,11), (210,13) and (300000,103).
* The helper that wrote break.py ran unit tests only on inputs outside
  the frozen domains: D=41, 42, 50, 61, 82, 211, 241 and 422; the primes
  211 and 241; the windows (1/8,41), (1/8,42), (1/6,41), (1/6,42),
  (1/4,41), (5,1) with an empty unit set, (2/3,7), (2,1) and (3,1); and F6
  with (r,p)=(30,7), (1000,7), (30030,7), (30,101) and (9699690,13). The
  last two compute log 101, but not with a frozen r.
* In both helpers' window tests (2,1) and (3,1), U_1 was supplied as the
  ten roots of unity rather than enumerated, because D=1 is a frozen F3
  input. Both obtained 130 and 900 unit pairs, before the pin and without
  seeing each other's code.
* The proof referee ran exact checks at p=211 and on random rational
  vectors; none touched a frozen domain.

## Deviation of the helper briefs from PREREG.md, disclosed

PREREG.md section 4 types the F6 key "k" as an integer and allows null
only after a failed search. Both helper briefs instead asked for null
when k cannot be certified. Both scripts follow the briefs. The case did
not occur, since k was certified for both r, so the certificate is
unaffected. A failed F5 Euler criterion would have been recorded under
"F5:euler_101" by break.py; the case did not occur.

## After the run

A post-run spot check with Python Decimal at 90 digits, used only as an
engineering witness and not as evidence, gave E_disp=6.2391e-38 for
r=510510 and 4.9735e-36 for r=255255. It also gave 1 for all five Euler
values at 101. This agrees with the certificate.

Both scripts were frozen before comparison and were written by helpers
of the same session from the same preregistration. Their agreement is a
representation cross-check, not blind independent-agent confirmation. No
other execution architecture is claimed.
