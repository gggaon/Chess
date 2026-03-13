from pathlib import Path

from chess_study.opening_book import OpeningBook


def test_search_by_name_and_eco() -> None:
    book = OpeningBook.from_json(Path("chess_study/data/openings.json"))

    names = [item.name for item in book.search("sicilian")]
    assert "Sicilian Defense" in names

    eco_names = [item.name for item in book.search("C60")]
    assert "Ruy Lopez" in eco_names


def test_match_and_suggestions() -> None:
    book = OpeningBook.from_json(Path("chess_study/data/openings.json"))

    matched = [item.name for item in book.match_by_moves(["e4", "e5", "Nf3"])]
    assert "Ruy Lopez" in matched

    suggestions = book.suggest_next_moves(["e4", "e5", "Nf3"])
    assert ("Ruy Lopez", "Nc6") in suggestions
