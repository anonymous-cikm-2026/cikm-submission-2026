# Script Overview

This repository ships the MIMIC-side helper utilities used to rebuild restricted inputs locally.

- `mimic/recreate_mimic_layout.py`: verifies selected local MIMIC tables and writes a manifest, with optional local copying into `data/mimic/staging/`.

The MIMIC helper script uses only the Python standard library.