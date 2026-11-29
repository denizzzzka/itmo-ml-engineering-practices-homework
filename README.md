# itmo-ml-engineering-practices-homework

ДЗ 1 и 2.

## Установка и обучение

Должен быть установленный uv. Из корня репозитория выполните следующие команды.

```bash
uv sync --locked
uv run --locked dvc pull prepare
uv run --locked python -m src.train
```

Обучение читает подготовленный `data/processed/winequality.csv` и создаёт `artifacts/model.pkl` и `artifacts/metrics.json`. В JSON записаны MAE на отложенной выборке, размеры выборок и seed. Чтобы собрать таблицу с нуля, вместо `dvc pull prepare` выполните `uv run --locked dvc repro`.

## Проверка кода

```bash
uv run ruff check .
uv run ruff format --check .
uv run pre-commit install
uv run pre-commit run --all-files
```

Пока новые Python-файлы вне индекса Git, их можно проверить явно командой `uv run pre-commit run --files src/__init__.py src/get_data.py src/prepare.py src/train.py`.

## ДЗ 2. Подготовка и восстановление данных

```bash
uv sync --locked
uv run --locked dvc repro
uv run --locked dvc dag
uv run --locked dvc status
```

`dvc repro` скачивает и проверяет CSV, затем собирает `data/processed/winequality.csv`. 

* `red` - только красное вино.
* `red-and-white` - красное и белое вино.

После смены варианта в `params.yaml` необходимо запустить `dvc repro` снова.

В проекте используется DVC remote `local`. После переключения на `data-v1` или `data-v2` команда `uv run --locked dvc pull` восстановит снимок из хранилища. Команда `uv run --locked dvc push` сохранит текущий снимок в remote.

## Датасет

Используется Wine Quality. CSV скачивается напрямую с UCI без токена. 

- [Отчёт по ДЗ 1](reports/hw-1.md)
- [Отчёт по ДЗ 2](reports/hw-2.md)
