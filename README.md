# 🤖 Gemini AI Assistant (Pet Project)

Минималистичный веб-сервис для общения с нейросетью Gemini (Google AI). Проект включает в себя бэкенд на FastAPI, базу данных для хранения истории запросов и чистый фронтенд.

## 🚀 Функционал
- **Чат в реальном времени:** Интеграция с моделью Gemini Flash.
- **История запросов:** Сохранение диалогов в SQLite (привязка по IP).

## 🛠 Стек технологий
- **Backend:** Python 3.12, FastAPI, SQLAlchemy.
- **Frontend:** HTML5, Tailwind CSS, JavaScript (marked.js).
- **DB:** SQLite.

## 📦 Как запустить

1. **Клонируйте репозиторий:**
2. **Создайте виртуальное окружение и установите зависимости**
    ```bash
   python -m venv <имя_окружения>
   pip install requirements.txt 
   ```
   Если установлен uv, то:
   ```bash
   uv sync
3. **Получите API-ключ на сайте https://aistudio.google.com/api-keys**
4. **Создайте .env файл и добавьте ключ туда, как .env.example**
5. **Запустите backend**
    ```bash
   uvicorn main:app --reload
6. **Запустите frontend через LiveServer в VSCode или в PyCharm**
7. ### Done✅ 
