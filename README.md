
# 🎯 GuideFarm — Фабрика AI-гайдов #DOBRO

Автоматизированная система создания и публикации цифровых образовательных гайдов с использованием искусственного интеллекта.

## 🚀 Возможности

- **Multi-LLM поддержка**: OpenAI GPT-4, Google Gemini, xAI Grok
- **Премиальный дизайн #DOBRO**: Красная надпись в старославянском стиле
- **Автоматизация**: От ниши до публикации за 2-3 минуты
- **REST API**: FastAPI с полной документацией
- **Telegram Bot**: Удобное управление через мессенджер
- **Маркетплейсы**: Интеграция с Ozon и Gumroad
- **Качественный PDF**: WeasyPrint с типографикой премиум-класса

## 📋 Быстрый старт

### 1. Установка зависимостей

Все зависимости установлены автоматически через Replit.

### 2. Настройка переменных окружения

Скопируйте `.env.sample` и заполните необходимые ключи:

```bash
# Минимум для работы
TELEGRAM_BOT_TOKEN=your_bot_token
OPENAI_API_KEY=your_openai_key  # или другой LLM провайдер (gemini, grok)
```

### 3. Запуск

Нажмите кнопку **Run** или выполните:

```bash
python main.py
```

Приложение запустит:
- FastAPI сервер на http://0.0.0.0:8000
- Telegram бот (если указан токен)
- API документация: http://0.0.0.0:8000/docs

### 4. Настройка Telegram бота

1. Найдите @BotFather в Telegram
2. Отправьте команду `/newbot`
3. Следуйте инструкциям и получите токен
4. Добавьте токен в Secrets как `TELEGRAM_BOT_TOKEN`

## 🎨 Фирменный стиль #DOBRO

Все обложки создаются в фирменном стиле:
- Красный титул в старославянском стиле
- Пергаментный фон (#FAF6EF)
- Минималистичный дизайн 1024×1024
- Качественная типографика

## 📊 API Endpoints

После запуска доступны эндпоинты:

- `GET /` - Health check
- `POST /api/guides/create` - Создать гайд
- `GET /api/guides/{guide_id}` - Получить гайд
- `GET /api/guides/{guide_id}/download` - Скачать ZIP
- `GET /api/analytics` - Получить аналитику
- `POST /api/marketplace/ozon/publish` - Публикация на Ozon
- `POST /api/marketplace/gumroad/publish` - Публикация на Gumroad

## 🤖 Telegram команды

- `/start` - Приветствие
- `/create` - Создать новый гайд
- `/analytics` - Просмотр статистики
- `/status` - Статус API ключей
- `/help` - Справка

## 🎯 Быстрый тест

1. Запустите проект
2. Откройте http://0.0.0.0:8000/docs
3. Попробуйте эндпоинт `POST /api/guides/create`:
```json
{
  "topic": "Заработок на AI",
  "model": "openai"
}
```

Или в Telegram боте: `/create`

## 📦 Структура проекта

```
GuideFarm/
├── backend/              # FastAPI приложение
│   ├── services/        # Сервисы (LLM, PDF, Images)
│   ├── integrations/    # Ozon, Gumroad
│   ├── db/             # База данных
│   └── app.py          # FastAPI app
├── main.py             # Telegram бот + запуск
├── data/               # База данных продуктов
├── guides/             # Сгенерированные гайды
├── covers/             # Обложки
└── downloads/          # ZIP архивыy
```

Система запустит:
- FastAPI сервер на `http://0.0.0.0:8000`
- Telegram бота (если настроен)

## 🎨 Бренд #DOBRO

### Фирменный стиль обложек

- **Титул**: Красная надпись "DOBRO" (#C1121F) в старославянском стиле
- **Орнамент**: Декоративные элементы в духе русских книжных миниатюр
- **Фон**: Пергаментный (#FAF6EF)
- **Типографика**: Засечные шрифты для заголовков, гротеск для текста

## 📡 API Endpoints

### Генерация гайда
```bash
POST /api/generate
{
  "topic": "Продуктивность с AI",
  "lang": "ru",
  "provider": "openai"
}
```

### Публикация
```bash
POST /api/publish
{
  "platform": "ozon",
  "product_id": "GF-2025-001"
}
```

### Статистика
```bash
GET /api/stats
```

### Скачивание продукта
```bash
GET /api/download/{product_id}
```

Возвращает ZIP-архив с PDF, обложкой и метаданными.

Полная документация: `http://localhost:8000/docs`

## 🤖 Telegram Bot

### Команды

- `/start` — Начало работы
- `/create` — Создать новый гайд
- `/analytics` — Просмотр статистики
- `/status` — Проверка API ключей
- `/help` — Справка

## 🏗 Архитектура

```
backend/
├── app.py              # FastAPI приложение
├── services/
│   ├── llm.py         # Multi-LLM сервис
│   ├── images.py      # Генерация обложек #DOBRO
│   ├── pdf.py         # PDF с типографикой
│   └── pack.py        # Упаковка артефактов
├── integrations/
│   ├── ozon.py        # Ozon Seller API
│   └── gumroad.py     # Gumroad API
└── db/
    ├── models.py      # Модели данных
    └── repo.py        # Репозиторий
```

## 🔧 Конфигурация

### LLM Провайдеры

```bash
LLM_PROVIDER=mistral  # openai|gemini|grok|mistral
```

### Image Провайдеры

```bash
IMG_PROVIDER=dalle    # dalle|stability
```

## 📦 Деплой на Replit

1. Форкните проект
2. Добавьте Secrets:
   - `TELEGRAM_BOT_TOKEN`
   - `MISTRAL_API_KEY` (или другой LLM)
3. Нажмите "Run"
4. Настройте Telegram webhook:

```bash
curl https://api.telegram.org/bot<TOKEN>/setWebhook?url=https://your-repl.replit.dev/bot<TOKEN>
```

## 🧪 Тестирование

```bash
# Проверка здоровья
curl http://localhost:8000/health

# Генерация тестового гайда
curl -X POST http://localhost:8000/api/generate \
  -H "Content-Type: application/json" \
  -d '{"topic":"AI для бизнеса","provider":"mistral"}'
```

## 📊 Мониторинг

Логи в формате JSON:
```json
{
  "time": "2025-01-26T12:00:00",
  "level": "INFO",
  "message": "Guide generation started"
}
```

## 🛠 Поддержка

- Документация API: `/docs`
- Telegram: @your_support_bot
- Issues: GitHub Issues

## 📝 Лицензия

MIT License

---

**#DOBRO** — Качественные образовательные материалы с AI
