# DWH Assistant — лабораторные работы

Учебный проект по AI-агентам: проектирование DWH с локальными моделями **до 4B**. Каждая лабораторная работа содержит свою инструкцию, примеры и результаты; общий код используется из Python-пакета `src/dwh_agent`.

## Лабораторные работы

| Работа | Содержание | Материалы |
|---|---|---|
| [01. DWH-агент](labs/01_dwh_agent/README.md) | Консольный чат, ручной разбор вызовов функций, сравнение промптов | [Пример автосалона: запрос и неизмененный ответ](labs/01_dwh_agent/examples/car_dealership.md) |
| [02. LangChain и память фактов](labs/02_fact_memory/README.md) | Профиль в JSON, буфер реплик и сводка, выбор сложности по уровню знаний | [Notebook](labs/02_fact_memory/notebooks/02_fact_memory.ipynb) · [Пример памяти](labs/02_fact_memory/examples/memory.json) |
| [03. RAG в диалоге](labs/03_rag/README.md) | Векторный поиск по регламентам DWH, ответы с источниками | [Выполненный Notebook](labs/03_rag/notebooks/03_rag.ipynb) · [Отчёт](labs/03_rag/reports/homework_3.md) |
| [04. Анкета в Langflow](labs/04_anketa/README.md) | Память по сессиям, RAG, If-Else, Loop и собственный FastMCP | [Граф](labs/04_anketa/anketa.json) · [Пример диалога](labs/04_anketa/demo.md) |

## Скриншоты работы агента в Langflow

В [примере с анкетой проекта DWH](screenshots/) Анна описывает задачу учёта поздних возвратов. Агент заполняет шесть полей из семи и спрашивает, как часто обновлять данные. После ответа «Ежедневно» он подбирает регламент и формирует рекомендации.

| Скриншот | Что видно в Langflow |
|---|---|
| [Граф во время запуска](screenshots/01-flow-running.png) | Весь граф, обе ветки If-Else и индикатор Running flow |
| [Следующий вопрос](screenshots/02-next-question.png) | Ветка False запрашивает частоту обновления данных |
| [Память анкеты · Qwen](screenshots/03-memory.png) | В профиле сохранены все семь полей, статус `complete` |
| [Знания · RAG](screenshots/04-rag.png) | На выходе блока видны темы `modeling` и `quality` и фрагменты регламента из `sales.md` |
| [MCP Tool · rules](screenshots/05-mcp.png) | Инструмент вернул список проверок качества данных для темы `quality` |
| [Loop · Done](screenshots/06-loop.png) | Цикл собрал результаты по обеим темам |
| [Итоговый Chat Output](screenshots/07-final.png) | Ответ агента с профилем, вопросом по модели данных, проверками и источниками |

## Быстрый старт

Windows, Python 3.12+. Все команды ниже выполняются **из корня репозитория**.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e .
.\.venv\Scripts\python.exe -m pip install -r requirements/notebook.txt
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/setup_models.ps1
```

Установка `-e .` связывает общий пакет с исходниками в `src/`; после изменения кода переустановка не нужна. Для работы только с лабораторной 01 зависимости Notebook можно пропустить. Установка моделей скачивает llama.cpp b11524 и Qwen 1.5B, 3B, 4B, проверяет SHA-256. По умолчанию модели находятся в `var/models/`, сервер — в `var/runtime/`.

**Лабораторная 01 — консольный чат:**

```powershell
.\.venv\Scripts\python.exe labs/01_dwh_agent/run_local.py --backend local-4b
```

**Лабораторная 02 — Notebook:**

```powershell
.\.venv\Scripts\python.exe -m ipykernel install --prefix .venv --name dwh-assistant --display-name "Python (DWH assistant)"
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/start_notebook.ps1
```

Выберите ядро **Python (DWH assistant)**. Для уже скачанных моделей задайте каталог, внутри которого лежат `models/` и `runtime/`; повторная загрузка не нужна:

```powershell
$env:DWH_ASSETS_DIR = 'D:\папка-с-моделями-и-runtime'
```

Эту переменную используют все лабораторные. Для CLI также доступен `--assets-dir`, для скриптов — `-AssetsDir`. Инструкции по CPU, OpenRouter, командам чата и перезапуску находятся в README соответствующей работы.

**Лабораторная 03 — чат с локальным векторным поиском.** После установки пакета, зависимостей Notebook и регистрации ядра выполните:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/setup_models.ps1 -IncludeRag
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/start_notebook.ps1 -Lab 03
```

При хранении моделей вне репозитория передайте один и тот же `-AssetsDir` обоим скриптам. [Описание лабораторной 03](labs/03_rag/README.md).

**Лабораторная 04** запускается в отдельном окружении Langflow. [Установка и запуск анкеты](labs/04_anketa/README.md).

## Структура

```text
labs/
  01_dwh_agent/        README, запуск, промпты, примеры, отчеты и доказательства работы 01
  02_fact_memory/     README, Notebook, память-пример, промпты и результаты работы 02
  03_rag/             база знаний, Notebook и отчёт по векторному поиску
  04_anketa/          импортируемый граф Langflow, запуск и проверка анкеты
src/dwh_agent/        общий Python-пакет и реализация лабораторных
configs/             профили серверов и манифест моделей
scripts/             установка моделей и запуск Notebook
requirements/        зависимости Notebook и проверенный снимок окружения
tests/              автоматические тесты
docs/               описание структуры и перехода со старых путей
var/                 локальные модели, сервер, логи и личная память (вне Git)
pyproject.toml       установка пакета и команды dwh-chat / dwh-memory-demo
README.md            оглавление и быстрый старт
```

[Архитектура и правила размещения файлов](docs/STRUCTURE.md) · [Переход со старой структуры](docs/MIGRATION.md)

## Проверки

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
.\.venv\Scripts\python.exe labs/02_fact_memory/verify_memory_restart.py
```

Unit-тесты не требуют сервера модели. Проверка перезапуска использует реальную модель и два независимых процесса. Сохранённые доказательства находятся внутри `labs/*/evidence/`; текущие логи — в `var/logs/`.

Модели, среда Python, личная память и ключи исключены из Git. Все ссылки на материалы относительные и работают при загрузке репозитория целиком.
