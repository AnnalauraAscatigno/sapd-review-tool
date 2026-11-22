from pathlib import Path

import pytest

from reviewtool.adapters import BibtexAdapter, CsvAdapter, RisAdapter

DATA = Path(__file__).parent / "data"


def test_csv_reads_all_records():
    records = CsvAdapter().read(DATA / "sample.csv")
    assert len(records) == 2


def test_csv_reads_fields():
    first = CsvAdapter().read(DATA / "sample.csv")[0]
    assert first.title == "Example paper one"
    assert first.authors == ["Rossi A.", "Bianchi B."]
    assert first.year == 2024
    assert first.doi == "10.1000/example1"
    assert first.source == "CSV"


def test_csv_missing_doi_is_empty():
    second = CsvAdapter().read(DATA / "sample.csv")[1]
    assert second.doi == ""


def test_csv_missing_file_gives_error():
    with pytest.raises(FileNotFoundError):
        CsvAdapter().read(DATA / "does_not_exist.csv")


def test_ris_reads_all_records():
    records = RisAdapter().read(DATA / "sample.ris")
    assert len(records) == 2


def test_ris_reads_fields():
    first = RisAdapter().read(DATA / "sample.ris")[0]
    assert first.title == "Example paper one"
    assert first.authors == ["Rossi, A.", "Bianchi, B."]
    assert first.year == 2024
    assert first.doi == "10.1000/example1"
    assert first.source == "RIS"


def test_ris_missing_doi_is_empty():
    second = RisAdapter().read(DATA / "sample.ris")[1]
    assert second.doi == ""


def test_bibtex_reads_all_records():
    records = BibtexAdapter().read(DATA / "sample.bib")
    assert len(records) == 2


def test_bibtex_reads_fields():
    first = BibtexAdapter().read(DATA / "sample.bib")[0]
    assert first.title == "Example paper one"
    assert first.authors == ["Rossi, A.", "Bianchi, B."]
    assert first.year == 2024
    assert first.doi == "10.1000/example1"
    assert first.source == "BibTeX"


def test_bibtex_missing_doi_is_empty():
    second = BibtexAdapter().read(DATA / "sample.bib")[1]
    assert second.doi == ""