# itmo-ml-engineering-practices-homework

ДЗ 1 курса.

## Установка и запуск

Должен быть установленный uv. Из корня репозитория выполните следующие команды.

```bash
uv sync --locked
uv run python -m src.get_data
uv run python -m src.train
```

Загрузчик сохраняет проверенный CSV в `data/raw/winequality-red.csv`. Обучение создаёт `artifacts/model.pkl` и `artifacts/metrics.json`. В JSON записаны MAE на отложенной выборке, размеры выборок и seed.

## Проверка кода

```bash
uv run ruff check .
uv run ruff format --check .
uv run pre-commit install
uv run pre-commit run --all-files
```

Пока новые Python-файлы ещё вне индекса Git, их можно проверить явно командой `uv run pre-commit run --files src/__init__.py src/get_data.py src/train.py`.

## Датасет

Используется Wine Quality. CSV скачивается напрямую с UCI без токена. Авторы набора — P. Cortez, A. Cerdeira, F. Almeida, T. Matos и J. Reis (2009). Лицензия — CC BY 4.0. [Карточка UCI](https://archive.ics.uci.edu/dataset/186/wine%2Bquality), [лицензия](https://creativecommons.org/licenses/by/4.0/), [исходный CSV](https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality/winequality-red.csv).

[Отчёт по ДЗ 1](reports/hw-1.md)
