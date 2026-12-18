# Automatic onboarding and refresh

After intake, establish the client identity, current repository and last verified private PlanCard archive from supplied context. Reuse a known destination when the user requests an update there. Never search unrelated clients. If a baseline is missing for an existing collection, reconstruct it privately from the index, approved files and evidence, or ask for the archive when unreliable. Do not reset IDs. Never use a different client's manifest.

Run the read-only comparison from the skill directory. Only scan an entirely authorized tree. For selected inputs use an isolated copy of the selection with relative paths preserved. Save the JSON in private work space.

- First intake with no prior collection — python -B scripts/plan_refresh.py INPUT
- Previously organized folder with files dropped anywhere — python -B scripts/plan_refresh.py ROOT --archive PLANCARD
- Separate new files or partial selection — python -B scripts/plan_refresh.py INPUT --archive PLANCARD --incoming

Use the previous manifest, matching audit and original hashes. Verify client identity and baseline integrity independently. Compare prior generated hashes where available and review any manual edits before regenerating. Generated guides, archive records and derivatives are context only. Detect other legacy metadata and staging artifacts manually.

## Route automatically

- onboarding — perform full intake and all quality checks.
- incremental_refresh — profile and audit new content. Compare coverage, dates, periods, totals, logical document identity and claim overlap with existing evidence even when filenames differ. Treat a newly named replacement as a revision.
- revision_review — handle new items too. Compare changed bytes with the prior version at the affected row, page or claim level. A filename match is a candidate only. Distinguish a new period, correction, reformatted copy and conflicting alternative. Retain both valid periods. Never resolve a conflict by modification date alone.
- reconcile — handle legacy mappings, duplicate copies, moves and missing items without inventing evidence. For legacy manifests missing repository paths, match original SHA-256 to exactly one authorized file, recover its actual relative path and preserve its ID. Verify earlier inclusion before backfilling missing audit records. Preserve historical manifests. Do not treat absent files as deletions. Resolve unavailable active evidence or mark the build incomplete.
- no_source_changes — report no source changes without rewriting verified outputs. Check requested derived repairs separately.

Always inspect all statuses regardless of overall mode. Resolve collisions before accepting replacements. Compare against prior held and excluded inputs too. Do not promote them automatically. Never treat a raw extract input as an approved packaged file. A new raw file in a synchronized collection may already be exposed. Alert the user promptly if unsafe. Keep holds out of the staged package and never remove live inputs without authorization.

## Merge and validate

Start from the verified active collection in separate staging. Keep accepted unchanged content and stable IDs. Allocate new IDs above the historical maximum including exclusions and retired records. Preserve logical source IDs for confirmed replacements with an incremented version, previous digest and private history. Retire invalidated evidence IDs, preserve unchanged claims and allocate fresh IDs to changed facts. Keep superseded bytes outside ingestion where available. Log any missing prior bytes.

Update affected guides, cross-category implications, time coverage, source maps, companion definitions, rollups, master, active manifest and audit. Preserve unaffected guides byte-for-byte unless shared metadata changes. Record old and new hashes, decisions, affected paths, changes to metrics and unresolved questions in a private change log. Run the full repository checker and eight retrieval probes against the merged snapshot. Check changed answers and at least one unchanged answer. Recheck live hashes immediately before a specifically authorized update. Keep a rollback snapshot. Apply only changed outputs and authorized source relocations. Verify the final package and rerun comparison against the new archive. Expect no source changes on a clean rerun.
