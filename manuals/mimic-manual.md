# MIMIC Manual

This repository does not redistribute raw MIMIC data. Instead, it provides the links and local scripts needed to rebuild the project-side MIMIC workspace from a credentialed copy.

## Official resources

- MIMIC-IV: https://physionet.org/content/mimiciv/
- MIMIC-IV Demo: https://physionet.org/content/mimiciv-demo/
- MIMIC-IV-ED: https://physionet.org/content/mimic-iv-ed/
- MIMIC Code Repository: https://github.com/MIT-LCP/mimic-code/
- PhysioNet credentialing: https://physionet.org/settings/credentialing/

## Local rebuild workflow

1. Obtain credentialed access on PhysioNet and download the MIMIC release needed for the paper.
2. Keep the downloaded files outside this repository.
3. Select the project-relevant tables by relative path.
4. Create a local manifest only:

   ```bash
   python scripts/mimic/recreate_mimic_layout.py ^
     --source C:\path\to\mimic-root ^
     --output data/mimic ^
     --tables hosp/patients.csv.gz hosp/admissions.csv.gz icu/icustays.csv.gz
   ```

5. If you need a local staged copy inside the repo workspace, add `--mode copy`. The copied files will land under `data/mimic/staging/`, which is ignored by git.

## MIMIC-IV-ED example

If the project uses ED tables, you can provide those explicitly:

```bash
python scripts/mimic/recreate_mimic_layout.py ^
  --source C:\path\to\mimic-iv-ed-root ^
  --output data/mimic ^
  --tables edstays.csv.gz triage.csv.gz vitalsign.csv.gz diagnosis.csv.gz
```

## Output contract

The script writes `data/mimic/MANIFEST.csv` containing relative table paths, file sizes, SHA-256 hashes, and whether the file was copied or only referenced.