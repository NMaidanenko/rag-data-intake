# RAG Data Intake

A Codex skill for implementation teams preparing media and marketing files for retrieval. It asks where the files are, what to review and where to save the result. It audits inputs before building a repository.

## Install

Open this repository on GitHub and copy its URL. In Codex, ask:

> Use $skill-installer to install the skill at skills/rag-data-intake from this GitHub repository: [paste repository URL]

Alternatively, copy the folder `skills/rag-data-intake` into your Codex skills directory. Use a new session if needed.

## Start

> $rag-data-intake Let’s start.

Or supply your source, approved selection and destination in one message. Ask for an audit only to get findings without a structured folder.

The skill organizes qualified evidence into Marketing Plan, Media Plan, Buy Sheets, Performance, Strategy and Creative. It keeps the audit, master evidence document and governance files outside the retrieval folder. Original inputs stay unchanged. The skill does not upload anything to a search service.

## Checks

The included Python 3.10+ checker uses the standard library. It verifies package structure, audit decisions, source hashes and references. The agent performs data profiling and evidence review separately. Run `python -B tests/test_intake.py` from the repository root for a fictional test case.

Keep client materials, credentials and generated repositories out of this public project.
