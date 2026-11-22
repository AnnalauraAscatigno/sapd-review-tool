from pathlib import Path

import pytest

from reviewtool.config import load_config
from reviewtool.importer import Importer
from reviewtool.storage import load_records, save_records

DATA = Path(__file__).parent / "data"


def test_importer_chooses_adapter_by_extension():
    importer = Importer()
    assert importer.import_file(DATA / "sample.csv")[0].source == "CSV"
    assert importer.import_file(DATA / "sample.ris")[0].source == "RIS"
    assert importer.import_file(DATA / "sample.bib")[0].source == "BibTeX"


def test_importer_unknown_format_gives_error():
    with pytest.raises(ValueError):
        Importer().import_file(DATA / "notes.txt")


def test_importer_gives_unique_ids():
    files = [DATA / "sample.csv", DATA / "sample.ris", DATA / "sample.bib"]
    records = Importer().import_files(files)
    ids = [r.id for r in records]
    assert len(records) == 6
    assert len(set(ids)) == 6


def test_save_and_load_records(tmp_path):
    records = Importer().import_file(DATA / "sample.csv")
    path = tmp_path / "records.json"
    save_records(path, records)
    assert load_records(path) == records


def test_load_config_default_when_file_is_missing(tmp_path):
    assert load_config(tmp_path / "none.json")["title_threshold"] == 0.9


def test_load_config_wrong_value_gives_error(tmp_path):
    path = tmp_path / "config.json"
    path.write_text('{"title_threshold": 5}', encoding="utf-8")
    with pytest.raises(ValueError):
        load_config(path)