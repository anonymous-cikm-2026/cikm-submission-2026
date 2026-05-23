# Data Layout

This directory separates the material that can be distributed with the paper package from the material that must be rebuilt locally.

- `final-approved-200/`: the final approved 200-point legal dataset committed directly in the repository.
- `reference-manuals/`: public ICD and legal manuals used in the paper experiments.
- `mimic/`: manifests and optional locally staged MIMIC tables created from a credentialed copy.

Only public manual files belong in `reference-manuals/`. Do not commit extracted text, local manifests, logs, or other working artifacts that can reveal internal pipeline details.

Do not commit raw credentialed MIMIC tables.