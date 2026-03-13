from __future__ import annotations

from pathlib import Path

from chess_study.opening_book import OpeningBook
from chess_study.study_manager import StudyManager

BASE_DIR = Path(__file__).resolve().parent
OPENINGS_PATH = BASE_DIR / "data" / "openings.json"
NOTES_PATH = BASE_DIR / "data" / "study_notes.json"


def print_menu() -> None:
    print("\n=== Chess Study Assistant ===")
    print("1) 오프닝 검색")
    print("2) 수순으로 오프닝 매칭")
    print("3) 다음 수 추천")
    print("4) 학습 노트 저장")
    print("5) 학습 노트 보기")
    print("0) 종료")


def parse_moves(raw: str) -> list[str]:
    return [part.strip() for part in raw.split() if part.strip()]


def main() -> None:
    book = OpeningBook.from_json(OPENINGS_PATH)
    study = StudyManager(NOTES_PATH)

    while True:
        print_menu()
        choice = input("선택 > ").strip()

        if choice == "1":
            query = input("검색어(오프닝명/eco) > ")
            results = book.search(query)
            if not results:
                print("결과가 없습니다.")
                continue
            for opening in results:
                print(f"\n- {opening.name} ({opening.eco})")
                for idea in opening.ideas:
                    print(f"  · {idea}")

        elif choice == "2":
            moves = parse_moves(input("수순 입력 (예: e4 e5 Nf3) > "))
            matches = book.match_by_moves(moves)
            if not matches:
                print("일치하는 오프닝이 없습니다.")
                continue
            print("일치 오프닝:")
            for opening in matches:
                print(f"- {opening.name} ({opening.eco})")

        elif choice == "3":
            moves = parse_moves(input("현재까지 수순 입력 > "))
            suggestions = book.suggest_next_moves(moves)
            if not suggestions:
                print("추천할 다음 수가 없습니다.")
                continue
            print("다음 수 후보:")
            for opening_name, next_move in suggestions:
                print(f"- {opening_name}: {next_move}")

        elif choice == "4":
            title = input("노트 제목 > ").strip()
            opening_name = input("관련 오프닝 > ").strip()
            content = input("학습 내용 > ").strip()
            note = study.add_note(title, opening_name, content)
            print(f"저장 완료: {note.title} ({note.created_at})")

        elif choice == "5":
            notes = study.load()
            if not notes:
                print("저장된 노트가 없습니다.")
                continue
            for note in notes:
                print(f"\n- {note.title} | {note.opening_name} | {note.created_at}")
                print(f"  {note.content}")

        elif choice == "0":
            print("종료합니다.")
            return

        else:
            print("올바른 번호를 입력하세요.")


if __name__ == "__main__":
    main()
