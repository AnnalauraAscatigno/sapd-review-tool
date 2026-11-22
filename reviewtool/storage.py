import json
from dataclasses import asdict
from pathlib import Path

from reviewtool.record import Record


def save_records(path, records):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump([asdict(r) for r in records], f, indent=2, ensure_ascii=False)


def load_records(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    try:
        return [Record(**item) for item in data]
    except TypeError:
        raise ValueError(f"The file {path} does not contain valid records")