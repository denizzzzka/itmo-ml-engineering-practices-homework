# itmo-ml-engineering-practices-homework

ДЗ 1–3.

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

Новые Python-файлы до добавления в индекс можно проверить командой `uv run --locked pre-commit run --files src/train.py src/experiments.py`.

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

## ДЗ 3. Трекинг экспериментов

Установка зависимостей и восстановление снимка `data-v2`.

```bash
uv sync --locked
uv run --locked dvc pull prepare
```

На другой машине без локального DVC remote `uv run --locked dvc repro`. Для этого в `params.yaml` используется `dataset_variant: red-and-white`.

MLflow.

```bash
mkdir -p .mlflow
uv run --locked mlflow server \
  --backend-store-uri sqlite:///.mlflow/tracking.db \
  --artifacts-destination .mlflow/artifacts
```

Во втором терминале три варианта одной командой.

```bash
uv run --locked python -m src.experiments
```

## Датасет

Используется Wine Quality. CSV скачивается напрямую с UCI без токена. 

- [Отчёт по ДЗ 1](reports/hw-1.md)
- [Отчёт по ДЗ 2](reports/hw-2.md)
- [Отчёт по ДЗ 3](reports/hw-3.md)
