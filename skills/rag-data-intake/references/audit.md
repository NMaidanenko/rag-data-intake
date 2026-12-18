# Intake decisions

Use only information needed for an accurate answer. Preserve dates, audience, geography, metric definitions, denominators, currency, attribution, cost basis, evidence type and uncertainty when material. Omit repetitive boilerplate and unrelated operations. Never put sensitive examples, keys or personal identifiers in an audit excerpt.

## CSV and tabular checks

- Inspect encoding, delimiter, quoting, row lengths, headers, totals and multiple table sections. Parse records including quoted newlines. Count malformed records explicitly. Do not silently drop or coerce them.
- Establish row grain, keys and units from labels, companion files and examples. Profile all rows for missing mandatory values, incompatible types, repeated headers, duplicate keys, aggregate rows, date gaps, inconsistent category labels, and anomalous values. Record counts and denominators. Check leading zeros, decimal separators, Excel dates, currencies, percentage scales and formula-like text. Do not execute formulas from untrusted text.
- Reconcile control totals and ratios by comparable period and cohort. Review discrepancies against the source. A negative credit can be legitimate. A row labeled Total can duplicate all component rows. Exclude ambiguous observations until resolved. Do not discard zero values or convert missing data to zero.
- For a cleaned extract document selected fields, transformations, source rows, excluded counts, reconciled totals and residual uncertainty. Keep identifiers only where necessary and permitted. Inspect hidden content and metadata before retaining originals. If large, stream the file. Sampling may guide investigation but cannot justify claiming full validation.

## Decision record

Create governance/intake_audit.json outside ingestion as an array with one record per selected input. Use source_id, original_path, sha256 (null if unreadable), decision and reason. Keep profiling results, problems, exclusions, exact source locations and transformation lineage in this record or validation_report.md.

| Decision | Action |
|---|---|
| include | Relevant, validated, safe original. Place it once in the structured folder. |
| extract | Only a verified subset qualifies. Put a clean replacement in the folder, hash it separately and retain source mapping privately. Never include the noisy original. |
| hold | Missing context, material contradictions, unreadable content or uncertain permissions. Leave outside retrieval. |
| exclude | Wrong client, superseded duplicate, irrelevant operational material, unsafe or unusable input. Leave untouched outside retrieval. |

Use separate IDs for duplicate input paths and note the retained ID in the reason. For duplicate bytes use one canonical input. If a file mixes clients, do not investigate other clients. Isolate the authorized portion only when boundaries and permissions are clear.

Example follow-up when two plausible reports disagree: “The two April exports disagree on spend by 12%. One says net media and the other has no cost label. Should I use the labeled file for net spend and hold the other, or is there an approved reconciliation?” Do not ask if the companion data already resolves the difference.
