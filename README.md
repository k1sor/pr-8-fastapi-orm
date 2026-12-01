# Практическая работа № 8. FastAPI + ORM

API для работы с пользователями и ролями на FastAPI и SQLAlchemy. Данные хранятся в PostgreSQL.

## Запуск

```bash
poetry install
poetry run alembic upgrade head
poetry run python api.py
```

Документация после запуска: http://127.0.0.1:8000/docs

## Методы

- `GET /users/select/{user_id}` — получить пользователя по id
- `POST /users/add` — добавить пользователя (параметры `user_name`, `user_role`)
- `PUT /users/update/{user_id}` — обновить пользователя
- `DELETE /users/delete/{user_id}` — удалить пользователя

## Подключение к БД

Строка подключения указана в `config.py` и `alembic.ini`:
`postgresql+psycopg2://postgres:postgres@localhost:5433/testtest`
