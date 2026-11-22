import re


def normalize_doi(doi):
    doi = doi.strip().lower()
    for start in ("https://doi.org/", "http://doi.org/", "https://dx.doi.org/", "doi:"):
        if doi.startswith(start):
            doi = doi[len(start):]
    return doi.strip()


def normalize_title(title):
    title = title.lower()
    title = re.sub(r"[^a-z0-9]+", " ", title)
    return title.strip()


class DuplicateStrategy:
    def find_duplicates(self, records):
        raise NotImplementedError


class DoiStrategy(DuplicateStrategy):
    def find_duplicates(self, records):
        pairs = []
        for i in range(len(records)):
            doi_i = normalize_doi(records[i].doi)
            if not doi_i:
                continue
            for j in range(i + 1, len(records)):
                if doi_i == normalize_doi(records[j].doi):
                    pairs.append((i, j))
        return pairs