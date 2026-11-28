# Restaurant AI Assistant

AI-ассистент для ресторана: отвечает на вопросы по меню через GigaChat API,
хранит историю диалога и меню в SQLite.

## Стек
- Python, FastAPI, Uvicorn
- SQLite (меню + история диалогов)
- GigaChat API (Сбер)

## Возможности
- `POST /chat` — диалог с ассистентом с учётом меню и истории (session_id)
- `GET /menu` — список блюд
- `GET /health` — healthcheck
- Swagger UI на `/docs`

## Запуск
1. `pip install -r requirements.txt`
2. Заполнить `.env` ключом GigaChat
3. `python seed.py`
4. `python -m uvicorn main:app --reload`

## Архитектура
- `db.py` — слой работы с SQLite
- `llm.py` — обёртка над GigaChat API, сборка system prompt из меню
- `main.py` — FastAPI-роуты

## Что можно улучшить
- RAG по меню через эмбеддинги
- Асинхронные запросы к LLM
- Тесты на pytest
