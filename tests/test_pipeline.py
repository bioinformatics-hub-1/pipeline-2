import csv
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pipeline import process

def test_process_writes_versioned_summary(tmp_path):
    source = tmp_path / "input.csv"
    with source.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["sample_id", "value"])
        writer.writeheader()
        writer.writerows([{"sample_id": "SYN-001", "value": "12"}, {"sample_id": "SYN-002", "value": "18"}])
    destination = tmp_path / "nested" / "result.json"
    result = process(str(source), str(destination))
    saved = json.loads(destination.read_text(encoding="utf-8"))
    assert result["status"] == "completed"
    assert result["row_count"] == 2
    assert saved["pipeline_version"] == "1.0.0"
    assert saved["summary"]["non_empty_cells"] == 4

def test_missing_input_raises(tmp_path):
    import pytest
    with pytest.raises(FileNotFoundError):
        process(str(tmp_path / "missing.csv"), str(tmp_path / "out.json"))
