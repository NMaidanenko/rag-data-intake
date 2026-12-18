# Repository contract

Use a stable filesystem-safe client key, keeping the actual advertiser name in metadata. Example for client key Acme.

```text
Acme/
  00_Acme_Repository_Index.md
  Marketing Plan/00_Acme_Marketing_Summary.md
  Media Plan/00_Acme_Media_Summary.md
  Buy Sheets/00_Acme_Investment_Summary.md
  Performance/00_Acme_Performance_Summary.md
  Strategy/00_Acme_Strategy_Summary.md
  Creative/00_Acme_Creative_Summary.md

Separate archive outside the indexed tree/
  Acme/PlanCard/
    summary.md
    governance/intake_audit.json
    governance/source_manifest.json
    governance/validation_report.md
```

Put each qualifying original or checked replacement in its best-fit category. Nested subject folders are optional. Cross-reference instead of duplicating. A source spanning strategy and creative can stay intact. Keep paired datasets and definitions together, preserving relative references. Avoid copying private contacts, administrative steps, credentials and unnecessary personal information into generated content. Flag inappropriate source material for exclusion before publishing.

## Guide design

Start each guide with YAML frontmatter. Use the exact category folder name, or Repository Index, and a consistent client identity. Include period and market in headings for retrieval even if metadata is ignored.

```yaml
---
client: "Acme"
category: "Performance"
document_role: curated_summary
coverage_through: "FY2026 Q3"
market: "US"
topics: ["paid search", "orders"]
---
```

Use repository_index for the index role. Include every guide path, source ID, exact relative source path, business question routing, key definitions and known conflicts. Never depend on a retriever reading the index or companion file first. Use self-contained paragraphs, short labeled tables, local source keys and source locators. Keep qualifications beside numbers. In Markdown tables escape pipes inside citations.

| Category | Coverage and source placement | Approximate tokens |
|---|---|---|
| Repository Index | Map and interpretation rules | 800–1,200 |
| Marketing Plan | Objectives, positioning, segments, occasions, markets, geography, constraints and market-entry models | 800–1,500 |
| Media Plan | Channel roles, audience, investment priorities, targeting, flight calendar and proposals versus execution | 1,000–2,000 |
| Buy Sheets | Planned, booked and actual amounts, rate basis, impressions, vendors and geographic splits | 1,000–1,500 |
| Performance | Business sales, platform outcomes, market differences, measurement, tests, uncertainty and exceptions | 2,000–3,500 |
| Strategy | Historical learnings, scenario trade-offs, future applicability and Implications for planning | 1,500–2,500 |
| Creative | Messages, formats, promotions, audience fit, diagnostics, results and gaps | 800–1,500 |

Adapt length to evidence. For missing categories publish a short coverage gap and the evidence needed. Never pad. Preserve content-rich detail in the master with the same six numbered headings and a final source register mapping every admitted ID to the packaged filename. Target roughly 50–150 KB for a substantial master. No embedded binaries.

## Manifest and automated checks

Write UTF-8 JSON. Include client, client_key, sources and optionally derived_files (relative paths of approved generated rollups and companion guides). Each include or extract decision must have exactly one matching record. For extracts, filename, repository_path and sha256 refer to the cleaned file. Keep the raw hash and input name in the private intake audit. Additional derived files must be independently reviewed and traceable to admitted sources. Example structure below uses illustrative values. Replace the digest with the real 64-character hex SHA-256.

```json
{
  "client": "Acme",
  "client_key": "Acme",
  "sources": [{
    "source_id": "SRC-001",
    "filename": "Q3.xlsx",
    "original_path": "incoming/Q3.xlsx",
    "repository_path": "Performance/Q3.xlsx",
    "document_type": "xlsx",
    "reporting_period": "2026 Q3",
    "publication_or_cover_date": null,
    "revision_metadata": null,
    "categories": ["Performance"],
    "evidence_types": ["reported"],
    "extraction_status": "processed",
    "sha256": "replace with verified digest"
  }],
  "derived_files": []
}
```

Keep failed and incomplete inputs in the private intake audit. Do not include out-of-scope files in a live deployment. Use a separate exceptions log for excluded items. Archive snapshots may retain older schemas. Adapt a staged manifest copy for verification without changing the historical record.

From the skill directory run the checker.

```text
python scripts/check_repository.py "path/to/Acme" "outside/index/Acme/PlanCard"
```

The checker reads the assembled tree and archive. It requires a full layout, forward-slash relative paths, exact source and guide paths in the index, master citations in the form described in evidence.md, and IDs matching the manifest. It flags extra files, partial extraction and duplicate source hashes for review. Missing files, changed bytes, invalid references or unapproved files block a clean result. It does not assess factual accuracy, determine authorization or change any files.
