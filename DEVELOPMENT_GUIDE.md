
# 🎓 GuideFarm - Полное руководство по технологиям

## 📚 Языки программирования и фреймворки

### 1. Python 3.11+ (Основной язык)

#### Изучаемые темы:
- **Асинхронное программирование**: `async/await`, `asyncio`
- **Типизация**: `typing`, `typing-extensions`, аннотации типов
- **Dataclasses и Pydantic**: валидация данных, модели
- **Контекстные менеджеры**: работа с файлами, ресурсами
- **Декораторы**: создание и использование
- **Генераторы и list comprehensions**

#### Ключевые библиотеки:

**FastAPI** (веб-фреймворк):
```python
# Изучить:
- Создание эндпоинтов (@app.get, @app.post)
- Dependency Injection
- Pydantic модели для валидации
- CORS middleware
- Обработка ошибок (HTTPException)
- Статические файлы (StaticFiles)
```

**python-telegram-bot** (Telegram Bot API):
```python
# Изучить:
- Application builder pattern
- Handlers (CommandHandler, CallbackQueryHandler, MessageHandler)
- Update и Context типы
- Inline keyboards (InlineKeyboardMarkup)
- Асинхронные обработчики
- Состояния пользователей (user_states)
```

**Pillow** (обработка изображений):
```python
# Изучить:
- Создание изображений (Image.new)
- Рисование (ImageDraw)
- Работа со шрифтами (ImageFont)
- Текстовые блоки с переносом
- Цветовые пространства RGB
```

**WeasyPrint** (генерация PDF):
```python
# Изучить:
- HTML to PDF конвертация
- CSS для печати (@page)
- Типографика и шрифты
- Пагинация и разрывы страниц
```

**OpenAI/Gemini/xAI SDK**:
```python
# Изучить:
- Инициализация клиентов
- Chat completion API
- Работа с промптами
- Обработка потоков (streaming)
- Управление токенами
```

---

## 🎨 Веб-технологии

### HTML5
```html
<!-- Изучить для PDF генерации: -->
- Семантическая разметка (h1-h6, p, ul, ol, table)
- Структура документа
- Метаданные
```

### CSS3
```css
/* Критически важно для #DOBRO стиля: */
- @page правила для печати
- Font-family и веб-шрифты
- Flexbox для макетов
- Цветовая палитра (#C1121F, #FAF6EF, #2C2416)
- Typography (line-height, letter-spacing)
- Margins и padding для печати
- Border и decorative elements
```

### Markdown
```markdown
# Изучить:
- Синтаксис заголовков (#, ##, ###)
- Списки (-, *, 1.)
- Таблицы
- Код блоки
- Жирный и курсивный текст
```

---

## 🗄️ Базы данных и хранение

### JSON
```python
# Изучить:
- json.dump() / json.load()
- Сериализация datetime
- ensure_ascii=False для кириллицы
- Структурирование данных
```

---

## 🔧 DevOps и инструменты

### Environment Variables
```bash
# Изучить .env управление:
- python-dotenv
- os.getenv() с дефолтами
- Секьюрити для API ключей
```

### Package Management
```bash
# UV (современный менеджер пакетов):
uv add <package>
uv remove <package>
uv sync
```

---

## 📖 API Integration

### REST API
```python
# Изучить:
- HTTP методы (GET, POST)
- Заголовки (headers)
- JSON payload
- Статус коды (200, 404, 500)
- Аутентификация (API keys)
- requests библиотека
```

### Ozon Seller API
```python
# Endpoints:
- /v2/product/import
- /v1/analytics/data
# Структура payload
# Client-Id и Api-Key аутентификация
```

---

## 🎯 Паттерны проектирования

### Architectural Patterns
```python
# Изучить:
1. Service Layer Pattern (backend/services/)
2. Repository Pattern (backend/db/repo.py)
3. Factory Pattern (для AI провайдеров)
4. Singleton Pattern (конфигурация)
5. Strategy Pattern (выбор LLM модели)
```

### Clean Architecture
```
backend/
├── services/     # Бизнес-логика
├── integrations/ # Внешние API
├── db/          # Хранение данных
└── app.py       # HTTP интерфейс
```

---

## 🧪 Практические задания

### Уровень 1: Основы
1. Создать простой FastAPI эндпоинт
2. Написать Telegram команду /test
3. Сгенерировать изображение с текстом в Pillow
4. Преобразовать Markdown в HTML

### Уровень 2: Интеграция
1. Добавить новый LLM провайдер (Claude)
2. Создать кастомный шаблон PDF
3. Реализовать кэширование запросов
4. Добавить rate limiting

### Уровень 3: Продвинутый
1. Реализовать систему очередей для генерации
2. Добавить WebSocket для real-time обновлений
3. Создать систему A/B тестирования промптов
4. Оптимизировать генерацию обложек

---

## 🔍 Отладка и тестирование

### Logging
```python
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Использование:
logger.info("Информация")
logger.error("Ошибка")
logger.debug("Отладка")
```

### Testing
```python
# pytest для тестирования:
def test_health():
    response = client.get("/health")
    assert response.status_code == 200
```

---

## 📚 Рекомендуемые ресурсы

### Python
- **Документация**: docs.python.org
- **Real Python**: realpython.com
- **PEP 8**: Style Guide for Python Code

### FastAPI
- **Официальная документация**: fastapi.tiangolo.com
- **Async SQLAlchemy**: для работы с БД

### Telegram Bots
- **python-telegram-bot docs**: docs.python-telegram-bot.org
- **Telegram Bot API**: core.telegram.org/bots/api

### AI/ML
- **OpenAI Cookbook**: github.com/openai/openai-cookbook
- **Prompt Engineering Guide**: promptingguide.ai

---

## 🎨 Фирменный стиль #DOBRO

### Цветовая палитра
```css
--dobro-red: #C1121F;        /* Титульный цвет */
--dobro-parchment: #FAF6EF;  /* Фон */
--dobro-text: #2C2416;       /* Основной текст */
--dobro-accent: #7A6857;     /* Акценты */
```

### Типографика
```css
font-family: 'Cormorant SC', serif;  /* Заголовки */
font-family: 'PT Sans', sans-serif;  /* Текст */
```

### Принципы дизайна
1. Минимализм и элегантность
2. Старославянская эстетика
3. Премиальное качество
4. Читабельность превыше всего

---

## 🚀 Roadmap изучения

### Неделя 1-2: Основы
- [ ] Python async/await
- [ ] FastAPI basics
- [ ] Telegram bot handlers
- [ ] Pillow основы

### Неделя 3-4: Интеграции
- [ ] LLM API (OpenAI/Gemini)
- [ ] PDF генерация
- [ ] Markdown rendering
- [ ] REST API patterns

### Неделя 5-6: Продвинутое
- [ ] Архитектурные паттерны
- [ ] Оптимизация производительности
- [ ] Error handling и logging
- [ ] Deployment на Replit

---

## 💡 Советы по изучению

1. **Практика**: Клонируйте проект и экспериментируйте
2. **Документация**: Всегда читайте официальные docs
3. **Дебаггинг**: Используйте `print()` и `logger.info()`
4. **Тестирование**: Тестируйте каждое изменение
5. **Git**: Коммитьте часто с понятными сообщениями

---

## 🎯 Ключевые концепции проекта

### 1. Автоматизация контента
- Генерация с помощью LLM
- Шаблонизация документов
- Batch processing

### 2. Multimodal работа
- Текст (Markdown → HTML → PDF)
- Изображения (обложки)
- Метаданные (JSON)

### 3. API интеграции
- Telegram для UX
- FastAPI для web
- Внешние marketplace API

### 4. Качество контента
- Типографика
- Брендинг #DOBRO
- Структурированность

---

**Помните**: Этот проект — отличная возможность изучить современный Python-стек и AI-интеграции на реальном примере! 🚀
