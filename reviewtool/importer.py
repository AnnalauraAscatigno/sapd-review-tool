from pathlib import Path

from reviewtool.adapters import BibtexAdapter, CsvAdapter, RisAdapter


class Importer:
    def __init__(self):
        self.adapters = {
            ".csv": CsvAdapter(),
            ".ris": RisAdapter(),
            ".bib": BibtexAdapter(),
        }

    def import_file(self, path):
        extension = Path(path).suffix.lower()
        adapter = self.adapters.get(extension)
        if adapter is None:
            raise ValueError(f"Unknown file format: {extension}")
        return adapter.read(path)

    def import_files(self, paths):
        records = []
        for path in paths:
            records.extend(self.import_file(path))
        for number, record in enumerate(records, start=1):
            record.id = f"P{number:04d}"
        return records