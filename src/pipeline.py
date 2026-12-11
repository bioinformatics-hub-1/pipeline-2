"""Synthetic downstream demonstration pipeline; standard-library implementation."""
import argparse
import csv
import json
from pathlib import Path

PIPELINE_ID = "downstream"
VERSION = "1.0.0"

def process(input_path: str, output_path: str) -> dict:
    source = Path(input_path)
    if not source.is_file():
        raise FileNotFoundError(f"Input file not found: {source}")
    with source.open("r", newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError("Input CSV must contain a header row")
        rows = list(reader)
    result = {
        "pipeline_id": PIPELINE_ID,
        "pipeline_version": VERSION,
        "input_file": source.name,
        "row_count": len(rows),
        "columns": list(reader.fieldnames),
        "status": "completed",
        "summary": {
            "non_empty_cells": sum(
                1 for row in rows for value in row.values()
                if value is not None and value.strip() != ""
            )
        },
        "demonstration_notice": "Synthetic data and illustrative processing only; not for clinical use."
    }
    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="Input CSV file")
    parser.add_argument("--output", required=True, help="Output JSON file")
    args = parser.parse_args()
    result = process(args.input, args.output)
    print(json.dumps({"status": result["status"], "rows": result["row_count"], "output": args.output}))

if __name__ == "__main__":
    main()
