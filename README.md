# CIKM Submission 2026 Review Package

This repository is organized so reviewers can immediately find the final approved legal dataset, the public reference manuals used in the paper, the MIMIC reconstruction path, and the project manuals in one place.

## What is in this repository

- `data/final-approved-200/`: the final legally approved 200-point release committed as a CSV file.
- `data/reference-manuals/`: public ICD and legal reference manuals used by the paper.
- `data/mimic/`: local workspace for MIMIC manifests and optional staged tables.
- `manuals/`: reviewer guide, data manual, and MIMIC manual.
- `scripts/`: small utilities for generating file manifests and staging local MIMIC tables.

## Legal and review note

Only the final approved 200-point package should be committed under `data/final-approved-200/`.
Only public reference manuals are committed under `data/reference-manuals/`; extracted working artifacts, logs, and source-project traces are intentionally excluded to preserve anonymity.
Raw MIMIC data must not be redistributed in this repository. Instead, this repo provides official links, usage notes, and scripts to recreate the local MIMIC layout from a credentialed copy.

## Quick start

1. Inspect the committed approved release in `data/final-approved-200/`.
2. Inspect the public manuals under `data/reference-manuals/`.
3. Read the reviewer-facing documents:
	- `manuals/reviewer-guide.md`
	- `manuals/data-manual.md`
	- `manuals/mimic-manual.md`
4. If you need MIMIC-derived resources locally, follow `manuals/mimic-manual.md` and use `scripts/mimic/recreate_mimic_layout.py`.

## Repository layout

```text
.
|-- data/
|   |-- README.md
|   |-- final-approved-200/
|   |   |-- federal_sentencing_legal_final_dataset_approved.csv
|   |   `-- README.md
|   |-- reference-manuals/
|   |   |-- README.md
|   |   |-- ICD-2019-manual/
|   |   `-- legal/
|   `-- mimic/
|-- manuals/
|   |-- data-manual.md
|   |-- mimic-manual.md
|   `-- reviewer-guide.md
`-- scripts/
	|-- README.md
	`-- mimic/
		|-- README.md
		`-- recreate_mimic_layout.py
```

## Suggested reviewer flow

Reviewers can inspect the repository structure, the approved 200-row legal dataset, the public manuals used by the paper, and the project documentation without any credentials. Reproducing MIMIC-based inputs still requires PhysioNet approval and a local copy of the relevant MIMIC release.