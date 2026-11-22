from pathlib import Path

from reviewtool.cli import main

DATA = Path(__file__).parent / "data"


def test_import_then_dedup(tmp_path, capsys):
    records = tmp_path / "records.json"
    result = tmp_path / "result.json"
    files = [str(DATA / "sample.csv"), str(DATA / "sample.ris"), str(DATA / "sample.bib")]

    assert main(["import", *files, "--output", str(records)]) == 0
    assert "Imported 6 records" in capsys.readouterr().out

    assert main(["dedup", "--input", str(records), "--output", str(result)]) == 0
    assert "Duplicates removed: 4" in capsys.readouterr().out


def test_missing_file_gives_clear_error(tmp_path, capsys):
    code = main(["import", str(tmp_path / "none.csv"), "--output", str(tmp_path / "out.json")])
    assert code == 1
    assert "Error:" in capsys.readouterr().err


def test_unknown_format_gives_clear_error(tmp_path, capsys):
    code = main(["import", str(DATA / "notes.txt"), "--output", str(tmp_path / "out.json")])
    assert code == 1
    assert "Unknown file format" in capsys.readouterr().err