from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path


@dataclass
class StudyNote:
    title: str
    opening_name: str
    content: str
    created_at: str


class StudyManager:
    def __init__(self, notes_path: Path) -> None:
        self.notes_path = notes_path
        self.notes_path.parent.mkdir(parents=True, exist_ok=True)

    def load(self) -> list[StudyNote]:
        if not self.notes_path.exists():
            return []

        raw = json.loads(self.notes_path.read_text(encoding="utf-8"))
        return [StudyNote(**item) for item in raw]

    def add_note(self, title: str, opening_name: str, content: str) -> StudyNote:
        notes = self.load()
        note = StudyNote(
            title=title,
            opening_name=opening_name,
            content=content,
            created_at=datetime.utcnow().isoformat(timespec="seconds") + "Z",
        )
        notes.append(note)
        self.notes_path.write_text(
            json.dumps([asdict(item) for item in notes], ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        return note
