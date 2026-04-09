# 🎨 CompetitorAI — мониторинг конкурентов в дизайн-нише

MVP приложение для анализа конкурентной среды дизайн-студий и анимационных агентств.
Принимает на вход текст / URL / изображение, использует **GPT-4o-mini** + **Selenium**
для сбора данных и возвращает структурированную аналитику с двумя ключевыми метриками
для дизайн-ниши: **`design_score`** (0–10) и **`animation_potential`** (0–10).

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o--mini-purple.svg)
![Selenium](https://img.shields.io/badge/Selenium-4.15+-orange.svg)

> Адаптация репозитория [Toxap/pem08](https://github.com/Toxap/pem08) под нишу
> «дизайн и анимация» по домашке курса PEm08 (вайб-кодинг с AI-агентом).

## 📋 Что делает

| Эндпоинт | Что принимает | Что отдаёт |
|---|---|---|
| `POST /analyze_text` | Текст лендинга / описание услуг конкурента | strengths, weaknesses, unique_offers, recommendations, summary, **design_score**, **animation_potential**, design_notes |
| `POST /analyze_image` | Файл (PNG/JPG/GIF/WEBP) баннера/упаковки/постера | description, marketing_insights, visual_style_score, recommendations, **design_score**, **animation_potential**, **typography_score**, **color_palette** |
| `POST /parse_demo` | URL сайта конкурента | Selenium → screenshot → GPT-4o Vision → полный набор полей анализа |
| `GET /history` | — | Последние 10 запросов из `history.json` |

## 🏗 Архитектура

```
pem08/
├── backend/
│   ├── main.py              # FastAPI приложение
│   ├── config.py            # Конфигурация (поддержка OpenAI direct + ProxyAPI)
│   ├── models/schemas.py    # Pydantic модели с design_score / animation_potential
│   └── services/
│       ├── openai_service.py    # GPT-4o-mini, обновлённые промпты под дизайн
│       ├── parser_service.py    # Selenium + Chrome headless
│       └── history_service.py   # JSON-история
├── frontend/                # Vanilla JS + HTML + CSS
├── desktop/                 # PyQt6 приложение, общается с локальным backend
├── data/                    # Скриншоты конкурентов и логи (gitignored)
├── docs.md                  # API документация
└── README.md
```

## 🚀 Запуск

### 1. Установка

```bash
git clone https://github.com/Seanix01/pem08.git
cd pem08
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Настройка `.env`

```env
# Прямой OpenAI ключ
OPENAI_API_KEY=sk-proj-...
OPENAI_MODEL=gpt-4o-mini
OPENAI_VISION_MODEL=gpt-4o-mini
NICHE=дизайн и анимация

# Альтернатива: ProxyAPI (если нет VPN)
# PROXY_API_KEY=...
```

### 3. Backend

```bash
python -m uvicorn backend.main:app --reload --port 8000
```

Откройте:
- http://localhost:8000 — веб-интерфейс
- http://localhost:8000/docs — Swagger UI
- http://localhost:8000/health — проверка работоспособности

### 4. Desktop (опционально)

```bash
pip install PyQt6
python desktop/main.py
```

PyQt6 окно подключается к backend на `localhost:8000`.

## 🎨 Что было адаптировано под нишу «дизайн»

Исходный шаблон [Toxap/pem08](https://github.com/Toxap/pem08) был изменён по 4 направлениям:

### 1. Pydantic-схемы (`backend/models/schemas.py`)

`CompetitorAnalysis` расширен полями:
- `design_score: int` (0-10) — общая оценка качества дизайна конкурента
- `animation_potential: int` (0-10) — потенциал использования motion-дизайна
- `design_notes: str` — короткие заметки про дизайн

`ImageAnalysis` расширен полями:
- `design_score`, `animation_potential`, `typography_score` (0-10)
- `color_palette: List[str]` — доминирующие цвета в HEX

### 2. Системные промпты (`backend/services/openai_service.py`)

Все 3 системных промпта (`analyze_text`, `analyze_image`, `analyze_website_screenshot`)
переписаны от лица **«арт-директора дизайн-студии»**, требуют JSON со всеми
новыми полями, оценивают конкурента именно с точки зрения визуальной коммуникации.

### 3. Конфигурация (`backend/config.py`)

- Добавлена поддержка прямого `OPENAI_API_KEY` (приоритетнее ProxyAPI)
- Свойства `active_api_key` / `active_base_url` для переключения провайдера
- Список конкурентов `competitor_urls` (5 российских дизайн-студий)
- Параметр ниши `niche="дизайн и анимация"`

### 4. Список конкурентов (для /parse_demo)

| # | Конкурент | URL |
|---|---|---|
| 1 | Студия Артемия Лебедева | https://www.artlebedev.ru |
| 2 | AIC | https://aic.ru |
| 3 | Red Keds | https://www.redkeds.com |
| 4 | Embacy | https://embacy.io |
| 5 | Setters | https://setters.ru |

## 📸 Демо

В папке `data/` лежат скриншоты работающего приложения:
- `screenshot_01_text_tab.png` — главная вкладка веб-интерфейса
- `screenshot_02_text_result.png` — пример анализа текста с design_score=8
- `screenshot_03_parse_result.png` — анализ aic.ru через Selenium + Vision
- `screenshot_04_history.png` — история запросов
- `screenshot_05_swagger.png` — Swagger UI с эндпоинтами
- `screenshot_06_desktop.png` — нативное PyQt6 окно

## 🛠 Как это сделано (вайб-кодинг)

Весь код написан через AI-агента (Claude Code) за ~30 минут. Промпты, диалог
с агентом, найденные баги и сравнение со временем ручной разработки — в отчёте
по домашке `Report_Competitor_Monitor.docx`.

## 📝 Лицензия

MIT License (по образцу оригинала)
