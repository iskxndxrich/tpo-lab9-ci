# ТПО, лабораторная работа № 9: CI/CD с GitHub Actions

[![Python autotests](https://github.com/iskxndxrich/tpo-lab9-ci/actions/workflows/run-tests.yml/badge.svg)](https://github.com/iskxndxrich/tpo-lab9-ci/actions/workflows/run-tests.yml)

Учебный репозиторий для лабораторной работы № 9 дисциплины «Тестирование программного обеспечения» (Московский политех, группа 231-336, Тимербаев И. А.).

Объект тестирования — модуль `calculator.py` и набор из 24 pytest-тестов `test_calculator.py` из лабораторной работы № 6. Каждый push и pull request в ветку `main` запускает workflow `.github/workflows/run-tests.yml`: он ставит Python 3.12 и 3.13, зависимости из `requirements.txt` и выполняет `pytest`. Результат каждого matrix-задания сохраняется артефактом `junit-python-<версия>` в формате JUnit XML.

## Состав

| Файл | Назначение |
|---|---|
| `calculator.py` | Класс `Calculator`: `add`, `divide`, `is_prime_number` |
| `test_calculator.py` | 24 тестовых случая с параметризацией и проверкой `ZeroDivisionError` |
| `requirements.txt` | Закреплённая версия `pytest==9.1.1` |
| `.github/workflows/run-tests.yml` | Описание непрерывной интеграции |

## Запуск локально

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest test_calculator.py -v
```

Ожидаемый итог: `24 passed`.

## Как устроен workflow

- Триггеры: `push` в `main`, `pull_request` в `main`, ручной запуск `workflow_dispatch`.
- Права токена урезаны: `permissions: contents: read`.
- Матрица `python-version: ["3.12", "3.13"]`, `fail-fast: false` — падение одной версии не скрывает результат другой.
- Шаги: `actions/checkout@v7` → `actions/setup-python@v7` → установка зависимостей → `python -m pytest ... --junitxml=reports/junit.xml`.
- Отчёт JUnit XML загружается шагом `actions/upload-artifact@v7` даже при падении тестов (`if: always()`).
- Сторонние действия закреплены по мажорным тегам; для более строгой воспроизводимости их можно заменить на полные SHA коммитов.
