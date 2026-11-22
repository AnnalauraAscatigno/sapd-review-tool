from reviewtool.record import Record


def test_create_record():
    r = Record(id="P01", title="A title", authors=["A. Rossi"], year=2024, doi="10.1/abc", source="Scopus")
    assert r.title == "A title"
    assert r.doi == "10.1/abc"


def test_missing_values():
    r = Record(id="P02", title="Another title")
    assert r.doi == ""
    assert r.authors == []