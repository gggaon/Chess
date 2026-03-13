from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True)
class Opening:
    name: str
    eco: str
    moves: list[str]
    ideas: list[str]


class OpeningBook:
    def __init__(self, openings: Iterable[Opening]) -> None:
        self.openings = list(openings)

    @classmethod
    def from_json(cls, path: Path) -> "OpeningBook":
        raw = json.loads(path.read_text(encoding="utf-8"))
        openings = [Opening(**item) for item in raw]
        return cls(openings)

    def search(self, query: str) -> list[Opening]:
        query = query.strip().lower()
        return [
            opening
            for opening in self.openings
            if query in opening.name.lower() or query in opening.eco.lower()
        ]

    def match_by_moves(self, moves: list[str]) -> list[Opening]:
        """Returns openings whose move order starts with the supplied moves."""
        normalized = [m.strip() for m in moves if m.strip()]
        if not normalized:
            return []

        return [
            opening
            for opening in self.openings
            if opening.moves[: len(normalized)] == normalized
        ]

    def suggest_next_moves(self, moves: list[str]) -> list[tuple[str, str]]:
        """Returns `(opening_name, next_move)` candidates."""
        matches = self.match_by_moves(moves)
        suggestions: list[tuple[str, str]] = []

        for opening in matches:
            if len(opening.moves) > len(moves):
                suggestions.append((opening.name, opening.moves[len(moves)]))

        return suggestions
