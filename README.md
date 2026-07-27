# AI Contact Backend API

Backend-сервис для лендинг-презентации разработчика.

Проект реализует API формы обратной связи с:
- валидацией данных;
- отправкой email уведомлений;
- AI-анализом обращений;
- rate limiting;
- логированием;
- обработкой ошибок.


## Стек технологий

### Backend

- Python 3.12
- FastAPI
- Pydantic v2
- Uvicorn

### AI

- OpenAI API
- AI анализ тональности и классификация обращения

### Email

- SMTP
- aiosmtplib

### Дополнительно

- Docker
- JSON файловое хранилище


# Запуск проекта


## Локальный запуск


### 1. Клонирование

```bash
git clone <repository_url>

cd ai_api_test
```
2. Создание окружения
python -m venv .venv

Активация:

Windows:

.venv\Scripts\activate

Linux/Mac:

source .venv/bin/activate
3. Установка зависимостей
pip install -r requirements.txt
4. Настройка переменных окружения

Создать файл:

.env

Пример:

APP_NAME=AI Contact API
APP_VERSION=1.0.0

DEBUG=True

HOST=0.0.0.0
PORT=8000


OPENAI_API_KEY=


SMTP_HOST=
SMTP_PORT=587
SMTP_USER=
SMTP_PASSWORD=

OWNER_EMAIL=
FROM_EMAIL=


RATE_LIMIT_REQUESTS=5
RATE_LIMIT_WINDOW=60
5. Запуск
uvicorn app.main:app --reload

API будет доступен:

http://127.0.0.1:8000

Swagger:

http://127.0.0.1:8000/docs

Docker запуск

Сборка:

docker compose build

Запуск:

docker compose up

API:

http://localhost:8000

app/

├── api/
│   └── routes/
│       ├── contact.py
│       ├── health.py
│       └── metrics.py
│

├── core/
│   ├── config.py
│   ├── enums.py
│   ├── exceptions.py
│   └── logger.py
│

├── middleware/
│   └── logging.py
│

├── schemas/
│   ├── ai.py
│   └── contact.py
│

├── services/
│   ├── ai_service.py
│   ├── contact_service.py
│   ├── email_service.py
│   ├── metrics_service.py
│   └── rate_limit_service.py
│

└── main.py