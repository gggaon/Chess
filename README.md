# Chess Study Assistant

체스 오프닝을 정리하고 학습 노트를 저장할 수 있는 간단한 CLI 프로그램입니다.

## 기능

- 오프닝명/`ECO` 코드 검색
- 현재 수순으로 오프닝 매칭
- 현재 수순 기준 다음 수 후보 추천
- 개인 학습 노트 저장 및 조회

## 빠른 시작

```bash
python -m chess_study.cli
```

## 테스트

```bash
python -m pytest -q
```

## 데이터 확장

오프닝 데이터는 `chess_study/data/openings.json`에서 관리합니다.
동일한 포맷으로 항목을 추가하면 검색/매칭/추천에 자동 반영됩니다.
