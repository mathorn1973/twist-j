# Post-run transcript comparison

NON-CANONICAL. NO AUTHORITY. L1. Claim #2143. Scope: candidate-C.

**MATCH**: 0 mismatches in the comparisons below.

The comparison was authored after both frozen transcripts were available. It reads only committed Git objects; it does not import either scientific program or execute a trajectory.

Output commit: `ac50eff03fa1dce9dc7d66e333a119853f76bdc6`. Joint scientific source pin: `04665d8fff34c6d6ce8b61c5cbfc2ee8e6539538`.

## Exact comparison counts

| Category | Checked | Matched | Mismatched |
| --- | ---: | ---: | ---: |
| A_ONLY_all_second_interval_archive_receiver_events | 25 | 25 | 0 |
| A_ONLY_first_interval_receiver_events | 25 | 25 | 0 |
| A_ONLY_screen_component_failure | 3 | 3 | 0 |
| active_account_by_input | 38575 | 38575 | 0 |
| alternate_census_record | 10 | 10 | 0 |
| alternate_first_receiver_event_inventory | 308 | 308 | 0 |
| alternate_selected_label | 10 | 10 | 0 |
| candidate_gate | 1120 | 1120 | 0 |
| complete_compound_account_by_input | 38600 | 38600 | 0 |
| contact_B_events_by_input | 11575 | 11575 | 0 |
| contact_component_failure_by_input | 69375 | 69375 | 0 |
| contact_component_gate_by_input | 69375 | 69375 | 0 |
| contact_gate_projection | 480 | 480 | 0 |
| contact_input_coverage | 309 | 309 | 0 |
| contact_overall_gate | 309 | 309 | 0 |
| contact_wrapper_pass | 308 | 308 | 0 |
| controlled_added_stock_account | 154 | 154 | 0 |
| controlled_complete_budget | 154 | 154 | 0 |
| cross_program_selected_label | 7 | 7 | 0 |
| family_distinct_counts | 1854 | 1854 | 0 |
| family_input_order | 1082 | 1082 | 0 |
| first_retention_B_event | 618 | 618 | 0 |
| full110_class_witness_against_printed_feature_table | 1240 | 1240 | 0 |
| full110_local_feature_against_contact_cell | 11575 | 11575 | 0 |
| initial_budget_by_preparation | 3850 | 3850 | 0 |
| initial_complete_budget | 154 | 154 | 0 |
| input_custody_crosscheck | 4 | 4 | 0 |
| label_order | 1 | 1 | 0 |
| literal_reference_against_printed_full110_feature | 926 | 926 | 0 |
| local_pretest_failure_witnesses | 160 | 160 | 0 |
| local_pretest_observation | 1280 | 1280 | 0 |
| local_pretest_parameters | 160 | 160 | 0 |
| local_pretest_positive_expected_cell | 160 | 160 | 0 |
| observed_receiver_matches_pretest_input | 11550 | 11550 | 0 |
| observed_receiver_matches_pretest_output | 11550 | 11550 | 0 |
| ordered_field_family_hash | 1082 | 1082 | 0 |
| primary_census_record | 9 | 9 | 0 |
| primary_completion_verdict_inventory | 1 | 1 | 0 |
| receiver_cell_by_input_and_cut | 81025 | 81025 | 0 |
| retention_B_events_by_input | 11575 | 11575 | 0 |
| retention_class_failure | 1545 | 1545 | 0 |
| retention_coverage | 309 | 309 | 0 |
| retention_family_gate | 618 | 618 | 0 |
| retention_literal_failure | 927 | 927 | 0 |
| screen_first_failure | 154 | 154 | 0 |
| screen_first_input_coverage | 154 | 154 | 0 |
| screen_overall_gate | 154 | 154 | 0 |
| screen_second_input_coverage | 154 | 154 | 0 |
| screen_selected_gate | 160 | 160 | 0 |
| shared_input_class_witness_value | 154 | 154 | 0 |
| source_boundary_gate | 160 | 160 | 0 |
| stock_complete_account | 161 | 161 | 0 |
| stock_manifest | 161 | 161 | 0 |
| stock_slot_count | 161 | 161 | 0 |
| valuation_initial_residues | 1 | 1 | 0 |
| valuation_old_receiver_exclusion | 1 | 1 | 0 |

## Scientific observations

The complete160-label order agrees. Six labels fail the local discriminator;154 pass the original-work screen, source boundary, actual native write and all50 crossed controls. No label passes LOCAL32 or SUM32.

The crossed S6 donor classes already split at full110. The local donor classes and joint classes collide at full111. These failure cuts, kinds and exact values agree. The old-only class split occurs at full127.

154 class witnesses choose different same-class input representatives. Every case is listed in COMPARISON.json with both input pairs, the cut, kind and a digest of the exact shared class/value pairs. The primary keeps the first representative; the alternate keeps the latest representative. Pair orientation alone is normalized and is not counted as a different representative.

A_ONLY retains its diagnostic status and all25 inputs. Its full0/107/110/142 field digests, compound accounts, shared active accounts, all contact cells/components/events, first-interval receiver events, complete second-interval receiver/archive events and retention failures agree. A_ONLY has no local two-class write at110.

## Custody and scope

The primary logical stdout is reconstructed by concatenating the two manifest parts with no inserted bytes. All part sizes, offsets, line counts and hashes, both full-stream hashes and both frozen scientific source hashes are checked. The primary's split-file storage is the already documented post-run layout deviation; the bytes remain unchanged.

Compound state hashes are deliberately excluded because the two programs declare different reserve serialization formats. Complete compound accounts are compared per input instead. Full ordered field-family hashes use the same declared compact JSON domain.

- No native rerun; equality of stored digests is checked, not recomputed from unprinted full fields.
- Primary-only feature tables, complete outgoing radiation inventories and donor slot inventories have no separately printed alternate counterpart. Shared supplied stock manifests, complete stock accounts, all reported active/compound accounts, and full ordered field digests are compared.
- A_ONLY full0 has no separately printed alternate active account; its compound account and field-family digest are compared.
- Primary A_ONLY first-interval archive-column events have no alternate counterpart; first-interval receiver events and all second-interval receiver/archive events are compared.
- Different internal cache and inverse-audit request counts are not equated.
- This report adds no status promotion or unlimited-time retention claim.

Reproduce this observational comparison from a checkout containing the output commit:

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 python3 -B notes/C-H3-COMMON-START-LINK-N/compare_outputs.py
```
