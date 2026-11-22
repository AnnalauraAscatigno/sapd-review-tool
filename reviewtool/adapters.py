import csv

from reviewtool.record import Record


def to_year(text):
    text = str(text).strip()
    if text[:4].isdigit():
        return int(text[:4])
    return None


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