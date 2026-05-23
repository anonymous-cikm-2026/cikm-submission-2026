from __future__ import annotations

import argparse
import csv
import hashlib
import shutil
from pathlib import Path


def sha256sum(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def stage_tables(source: Path, output: Path, tables: list[str], mode: str) -> int:
    manifest_path = output / "MANIFEST.csv"
    staging_root = output / "staging"
    rows: list[list[object]] = []

    for table in tables:
        relative_path = Path(table)
        source_path = source / relative_path
        if not source_path.is_file():
            raise SystemExit(f"Missing MIMIC table: {source_path}")

        action = "referenced"
        staged_path = ""
        if mode == "copy":
            destination = staging_root / relative_path
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source_path, destination)
            action = "copied"
            staged_path = destination.relative_to(output).as_posix()

        rows.append(
            [
                relative_path.as_posix(),
                staged_path,
                source_path.stat().st_size,
                sha256sum(source_path),
                action,
            ]
        )

    output.mkdir(parents=True, exist_ok=True)
    with manifest_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            ["relative_path", "staged_path", "size_bytes", "sha256", "action"]
        )
        writer.writerows(rows)

    return len(rows)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create a local MIMIC manifest and optionally copy selected tables."
    )
    parser.add_argument("--source", type=Path, required=True, help="Local MIMIC root.")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("data/mimic"),
        help="Output directory for the manifest and optional staging area.",
    )
    parser.add_argument(
        "--tables",
        nargs="+",
        required=True,
        help="Relative table paths under the MIMIC root.",
    )
    parser.add_argument(
        "--mode",
        choices=["manifest", "copy"],
        default="manifest",
        help="Whether to only record files or also copy them into data/mimic/staging/.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if not args.source.is_dir():
        raise SystemExit(f"Source directory does not exist: {args.source}")

    count = stage_tables(args.source, args.output, args.tables, args.mode)
    print(f"Processed {count} MIMIC table(s) into {args.output}")


if __name__ == "__main__":
    main()