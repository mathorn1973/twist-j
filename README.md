# TWIST-J

TWIST-J tests one risky hypothesis: physical reality is a closed, exact,
deterministic integer system; continuum, geometry, probability, and fields are
readings of it.

**State: ACTIVE. Public Canon v122 is the normative public ledger.** Authority is
the public `main` branch at the tag `canon-v122`; see [STATUS.md](STATUS.md) and
[POLICY.md](POLICY.md). An identical ACTIVE form on a branch other than
`main` remains only an activation candidate until the reviewed activation
commit and tag are public.

The repository holds the Canon, preregistered probes, exact verifiers, data
manifests, and independent reproductions.

## Canon entry points

- [Core](canon/CORE.md): compact orientation with claim IDs and statuses.
- [Canon](canon/CANON.md): the normative Public Canon v122 text.
- [Registry](canon/REGISTRY.tsv): the authoritative current claim ledger.
- [Frontier](canon/FRONTIER.md): the generated live hypotheses and obligations.
- [Ledger architecture](canon/LEDGER.md): dependencies, evidence, history, and
  cross-layer gates.

## Versioning

Public Canon releases are numbered with positive integers beginning at `1`.
The current release is Public Canon v122, tagged `canon-v122`.
There are no decimal Canon versions such as `1.1` or `1.2`; non-normative
documentation corrections do not create a new Canon.

## Official channels

- Website: [twistj.com](https://twistj.com)
- Canon landing page: [twistj.com/canon](https://twistj.com/canon/)
- Research record: [ORCID 0009-0008-5463-278X](https://orcid.org/0009-0008-5463-278X)
- Updates: [@amthorn73 on X](https://x.com/amthorn73)

## Contributing

This project has a rigorous contribution process to maintain the integrity of the Public Canon. Before contributing:

1. **Read the governance files**: `STATUS.md` declares authority, `POLICY.md` is the binding policy, and `AGENTS.md` is the operating manual.

2. **Run the verification checks**: From the repository root, run:
   ```bash
   python3 tools/check_policy.py
   python3 tools/check_ledger.py
   python3 tools/check_canon.py
   ```
   Use a full clone: `check_canon.py` tests that the declared content commit is an ancestor of `HEAD`, so it can fail in a shallow clone. All checks must pass before proposing changes.

3. **Fork and branch**: Fork the repository and create a branch from `main` with a short descriptive name. A probe uses the branch `probe/P-NAME` (`POLICY.md`, section 3).

4. **Make your changes**: Keep changes small and single-purpose. Reference claim IDs (see `canon/REGISTRY.tsv`) where applicable.

5. **Submit a Pull Request**: Follow the [pull request template](.github/pull_request_template.md). Ensure all checklist items are addressed.

6. **Pass CI**: On a pull request the workflow runs an x86_64 and an aarch64 job. The required `check` job passes only if both succeed.

See `.github/workflows/policy.yml` for the full CI configuration.
