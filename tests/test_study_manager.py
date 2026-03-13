from pathlib import Path

from chess_study.study_manager import StudyManager


def test_add_and_load_note(tmp_path: Path) -> None:
    notes_path = tmp_path / "notes.json"
    manager = StudyManager(notes_path)

    manager.add_note("루이로페즈 핵심", "Ruy Lopez", "...a6 이후 플랜 정리")
    notes = manager.load()

    assert len(notes) == 1
    assert notes[0].title == "루이로페즈 핵심"
    assert notes[0].opening_name == "Ruy Lopez"
