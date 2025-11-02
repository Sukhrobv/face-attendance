# Face Attendance

Монорепозиторий проекта распознавания лиц для отметки посещаемости.

## Быстрый старт (локально)
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r backend/requirements.txt
uvicorn backend.app.main:app --reload --port 8080
```

Открой: http://localhost:8080/health

## Docker
```bash
make -C ops up
make -C ops down
```

## Тесты
```bash
pytest -q
```
