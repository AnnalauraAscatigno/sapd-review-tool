from reviewtool.duplicates import (
    Deduplicator,
    DoiStrategy,
    TitleStrategy,
    normalize_doi,
    normalize_title,
)
from reviewtool.record import Record


def make(id, title, doi=""):
    return Record(id=id, title=title, doi=doi)


def test_normalize_doi():
    assert normalize_doi("https://doi.org/10.1000/ABC") == "10.1000/abc"
    assert normalize_doi("doi:10.1000/abc") == "10.1000/abc"


def test_normalize_title():
    assert normalize_title("Walkable Area Segmentation: A Survey!") == "walkable area segmentation a survey"


def test_doi_strategy_finds_same_doi():
    records = [
        make("a", "Paper one", "10.1000/abc"),
        make("b", "Paper one, other version", "https://doi.org/10.1000/ABC"),
        make("c", "Paper two", "10.1000/xyz"),
    ]
    assert DoiStrategy().find_duplicates(records) == [(0, 1)]


def test_doi_strategy_ignores_missing_doi():
    records = [make("a", "Paper one"), make("b", "Paper one")]
    assert DoiStrategy().find_duplicates(records) == []


def test_title_strategy_finds_similar_titles_without_doi():
    records = [
        make("a", "Walkable area segmentation: a survey"),
        make("b", "Walkable Area Segmentation - A Survey"),
        make("c", "Depth estimation on small devices"),
    ]
    assert TitleStrategy().find_duplicates(records) == [(0, 1)]


def test_title_strategy_does_not_merge_different_dois():
    records = [
        make("a", "Same title", "10.1000/one"),
        make("b", "Same title", "10.1000/two"),
    ]
    assert TitleStrategy().find_duplicates(records) == []


def test_title_strategy_threshold_can_change_result():
    records = [
        make("a", "Obstacle detection for blind people"),
        make("b", "Obstacle detection for blind pedestrians"),
    ]
    assert TitleStrategy(threshold=0.8).find_duplicates(records) == [(0, 1)]
    assert TitleStrategy(threshold=0.99).find_duplicates(records) == []


def test_deduplicator_keeps_first_and_counts_removed():
    records = [
        make("a", "Paper one", "10.1000/abc"),
        make("b", "Paper one again", "10.1000/ABC"),
        make("c", "Walkable area segmentation: a survey"),
        make("d", "Walkable Area Segmentation - A Survey"),
        make("e", "Depth estimation on small devices"),
    ]
    kept, removed = Deduplicator([DoiStrategy(), TitleStrategy()]).remove_duplicates(records)
    assert [r.id for r in kept] == ["a", "c", "e"]
    assert [r.id for r in removed] == ["b", "d"]


def test_deduplicator_with_empty_list():
    kept, removed = Deduplicator([DoiStrategy(), TitleStrategy()]).remove_duplicates([])
    assert kept == []
    assert removed == []