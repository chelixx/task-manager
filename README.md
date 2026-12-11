# Taskboard

Небольшое веб-приложение для личного списка задач. Backend написан на Python и FastAPI, интерфейс — статичные HTML/CSS/JavaScript-файлы без frontend-фреймворков.

## Запуск

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Открой <http://127.0.0.1:8000>.

## API (MVP)

- `GET /api/tasks` — получить список задач.
- `POST /api/tasks` — добавить задачу, JSON: `{"title": "Прочитать документацию"}`.
## hash change test ##
another fictious update
