# AI Contact Backend API

Backend-сервис для обработки обращений через форму обратной связи.

Проект предоставляет REST API для отправки контактных сообщений, выполняет AI-анализ текста обращения с помощью Google Gemini, отправляет email-уведомления и ведёт базовую статистику работы сервиса.

## Возможности

* REST API на FastAPI
* Валидация входящих данных через Pydantic
* AI-анализ обращений:

  * определение категории сообщения;
  * анализ тональности текста
* Отправка email:

  * уведомление владельцу сайта;
  * подтверждение пользователю
* Rate limiting для защиты от спама
* Логирование HTTP-запросов
* Глобальная обработка ошибок
* CORS настройка
* Swagger/OpenAPI документация
* Хранение служебных данных в JSON-файлах

# Технологический стек

## Backend

* Python 3.12
* FastAPI
* Pydantic v2
* Uvicorn

## AI

* Google Gemini API
* Gemini используется для анализа текста обращения:

  * классификация типа запроса;
  * определение тональности сообщения.

При недоступности AI-сервиса используется fallback-логика, которая позволяет приложению продолжить работу.

## Email

* SMTP
* aiosmtplib

## Storage

Для хранения служебных данных используется файловая система:

* логи запросов;
* статистика;
* данные rate limiting.

# Архитектура проекта

Проект построен по слоистой архитектуре:

```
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
│   ├── logger.py
│   └── request_context.py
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
```

## Основные компоненты

### Routes

Отвечают за:

* обработку HTTP-запросов;
* валидацию данных;
* возврат API-ответов.

### Services

Содержат бизнес-логику:

* `ContactService` — обработка обращений;
* `AIService` — работа с Gemini API;
* `EmailService` — отправка писем;
* `RateLimitService` — защита от спама;
* `MetricsService` — сбор статистики.

### Core

Общие компоненты приложения:

* конфигурация;
* обработчики исключений;
* логирование.

# Установка и запуск

## Клонирование проекта

```bash
git clone <repository_url>

cd ai_api_test
```

## Создание виртуального окружения

Windows:

```bash
python -m venv .venv

.venv\Scripts\activate
```

Linux / macOS:

```bash
python -m venv .venv

source .venv/bin/activate
```

## Установка зависимостей

```bash
pip install -r requirements.txt
```

# Настройка окружения

Создайте файл `.env` в корне проекта.

Пример:

```env
APP_NAME=AI Contact API
APP_VERSION=1.0.0

DEBUG=True

HOST=0.0.0.0
PORT=8000


GEMINI_API_KEY=your_api_key
GEMINI_MODEL=gemini-2.5-flash


SMTP_HOST=smtp.example.com
SMTP_PORT=587
SMTP_USER=username
SMTP_PASSWORD=password

OWNER_EMAIL=owner@example.com
FROM_EMAIL=no-reply@example.com


RATE_LIMIT_REQUESTS=5
RATE_LIMIT_WINDOW=60


CORS_ORIGINS=http://localhost:3000
```

## Переменные окружения

| Переменная          | Описание                   |
| ------------------- | -------------------------- |
| APP_NAME            | Название приложения        |
| APP_VERSION         | Версия API                 |
| GEMINI_API_KEY      | API ключ Google Gemini     |
| GEMINI_MODEL        | Используемая модель Gemini |
| SMTP_HOST           | SMTP сервер                |
| SMTP_PORT           | SMTP порт                  |
| SMTP_USER           | SMTP пользователь          |
| SMTP_PASSWORD       | SMTP пароль                |
| OWNER_EMAIL         | Email владельца сайта      |
| FROM_EMAIL          | Email отправителя          |
| RATE_LIMIT_REQUESTS | Количество запросов        |
| RATE_LIMIT_WINDOW   | Временное окно ограничения |

# Запуск приложения

Локальный запуск:

```bash
uvicorn app.main:app --reload
```

После запуска:

API:

```
http://127.0.0.1:8000
```

Swagger документация:

```
http://127.0.0.1:8000/docs
```

# Docker запуск

Сборка:

```bash
docker compose build
```

Запуск:

```bash
docker compose up
```

После запуска:

```
http://localhost:8000
```

# API

## POST /api/contact

Создание нового обращения.

### Request

```json
{
  "name": "Ivan",
  "email": "ivan@example.com",
  "phone": "+77000000000",
  "comment": "I want to know more about your service"
}
```

### Response

```json
{
  "success": true,
  "message": "Your request has been successfully received.",
  "category": "Sales",
  "sentiment": "Positive"
}
```

## GET /api/health

Проверка состояния сервиса.

Ответ:

```json
{
  "status": "ok",
  "version": "1.0.0"
}
```

## GET /api/metrics

Получение статистики приложения.

Пример ответа:

```json
{
  "total_requests": 15,
  "spam_blocked": 2,
  "ai_failures": 1
}
```

# Обработка ошибок

Приложение использует единый механизм обработки ошибок.

Поддерживаемые случаи:

* превышение лимита запросов;
* ошибки AI-сервиса;
* ошибки отправки email;
* внутренние ошибки приложения.

Основные HTTP статусы:

| Код | Описание                  |
| --- | ------------------------- |
| 201 | Обращение успешно создано |
| 429 | Слишком много запросов    |
| 503 | Внешний сервис недоступен |
| 500 | Внутренняя ошибка сервера |

# Логирование

Все запросы записываются в файл:

```
app/storage/logs/app.log
```

Каждая запись содержит:

* время запроса;
* HTTP метод;
* путь;
* IP клиента;
* статус ответа;
* время выполнения;
* идентификатор запроса.

# AI Integration

Google Gemini используется для анализа комментариев пользователей.

Процесс:

```
User message

      ↓

FastAPI

      ↓

AIService

      ↓

Gemini API

      ↓

Category + Sentiment

      ↓

Email notification
```

Если Gemini недоступен:

* ошибка записывается в лог;
* увеличивается счетчик AI ошибок;
* используется fallback-ответ.

# Лицензия

Проект создан для учебных целей.
