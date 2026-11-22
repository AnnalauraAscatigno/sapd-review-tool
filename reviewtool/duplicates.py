import re
from difflib import SequenceMatcher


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


class TitleStrategy(DuplicateStrategy):
    def __init__(self, threshold=0.9):
        self.threshold = threshold

    def find_duplicates(self, records):
        pairs = []
        for i in range(len(records)):
            for j in range(i + 1, len(records)):
                both_have_doi = records[i].doi.strip() != "" and records[j].doi.strip() != ""
                if both_have_doi:
                    continue
                title_i = normalize_title(records[i].title)
                title_j = normalize_title(records[j].title)
                if not title_i or not title_j:
                    continue
                if SequenceMatcher(None, title_i, title_j).ratio() >= self.threshold:
                    pairs.append((i, j))
        return pairs


class Deduplicator:
    def __init__(self, strategies):
        self.strategies = strategies

    def remove_duplicates(self, records):
        to_remove = set()
        for strategy in self.strategies:
            for i, j in strategy.find_duplicates(records):
                if i not in to_remove:
                    to_remove.add(j)
        kept = [r for n, r in enumerate(records) if n not in to_remove]
        removed = [r for n, r in enumerate(records) if n in to_remove]
        return kept, removed