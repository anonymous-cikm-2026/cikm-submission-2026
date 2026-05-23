# Reviewer Guide

This repository is arranged to make the data story easy to inspect during review.

## What reviewers can verify immediately

- the approved 200-row legal dataset is committed under `data/final-approved-200/`,
- the public reference manuals used in the paper are committed under `data/reference-manuals/`,
- the committed legal release is the final CSV reviewers should inspect,
- how the approved release should be documented: `manuals/data-manual.md`,
- how MIMIC-derived inputs are rebuilt without redistribution: `manuals/mimic-manual.md`,
- which helper scripts are provided: `scripts/README.md`.

## Anonymity note

The repository includes only public source manuals and excludes source-project logs, extracted text exports, and local manifests that could reveal internal paths or workflow details.

## What requires separate access

MIMIC data are not redistributed here. Reproducing MIMIC-derived inputs requires a credentialed PhysioNet account, the signed data use agreement, and a local copy of the relevant MIMIC release.

## Intended workflow

1. Inspect the approved release under `data/final-approved-200/`.
2. Inspect the public manuals under `data/reference-manuals/`.
3. Inspect `federal_sentencing_legal_final_dataset_approved.csv` directly.
4. Follow `manuals/mimic-manual.md` if you need to reproduce the local MIMIC-side inputs.

This keeps the repository reviewable while respecting legal restrictions on restricted clinical data.