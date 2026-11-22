import csv

import bibtexparser
import rispy

from reviewtool.record import Record


def to_year(text):
    text = str(text).strip()
    if text[:4].isdigit():
        return int(text[:4])
    return None


def get_field(entry, name):
    field = entry.fields_dict.get(name)
    if field is None:
        return ""
    return field.value.replace("{", "").replace("}", "").strip()


class RecordAdapter:
    def read(self, path):
        raise NotImplementedError


class CsvAdapter(RecordAdapter):
    def read(self, path):
        records = []
        with open(path, encoding="utf-8", newline="") as f:
            for number, row in enumerate(csv.DictReader(f), start=1):
                authors = [a.strip() for a in row.get("authors", "").split(";") if a.strip()]
                records.append(
                    Record(
                        id=f"csv-{number}",
                        title=row.get("title", "").strip(),
                        authors=authors,
                        year=to_year(row.get("year", "")),
                        doi=row.get("doi", "").strip(),
                        source="CSV",
                    )
                )
        return records


class RisAdapter(RecordAdapter):
    def read(self, path):
        records = []
        with open(path, encoding="utf-8") as f:
            entries = rispy.load(f)
        for number, entry in enumerate(entries, start=1):
            title = entry.get("title") or entry.get("primary_title") or ""
            records.append(
                Record(
                    id=f"ris-{number}",
                    title=title.strip(),
                    authors=list(entry.get("authors", [])),
                    year=to_year(entry.get("year", "")),
                    doi=entry.get("doi", "").strip(),
                    source="RIS",
                )
            )
        return records


class BibtexAdapter(RecordAdapter):
    def read(self, path):
        records = []
        library = bibtexparser.parse_file(str(path))
        for number, entry in enumerate(library.entries, start=1):
            authors = [a.strip() for a in get_field(entry, "author").split(" and ") if a.strip()]
            records.append(
                Record(
                    id=f"bib-{number}",
                    title=get_field(entry, "title"),
                    authors=authors,
                    year=to_year(get_field(entry, "year")),
                    doi=get_field(entry, "doi"),
                    source="BibTeX",
                )
            )
        return records