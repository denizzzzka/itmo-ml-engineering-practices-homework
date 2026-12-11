# itmo-ml-engineering-practices-homework

ДЗ 1–4.

## Установка и обучение

Должен быть установленный uv. Из корня репозитория выполните следующие команды.

```bash
uv sync --locked
uv run --locked dvc pull prepare
uv run --locked python -m src.train
```

Обучение читает подготовленный `data/processed/winequality.csv` и создаёт `artifacts/model.pkl` и `artifacts/metrics.json`. В JSON записаны MAE на отложенной выборке, размеры выборок и seed. Чтобы собрать только таблицу с нуля, выполните `uv run --locked dvc repro prepare`.

## Проверка кода

```bash
uv run ruff check .
uv run ruff format --check .
uv run pre-commit install
uv run pre-commit run --all-files
```

Новые Python-файлы до добавления в индекс можно проверить командой `uv run --locked pre-commit run --files src/pipeline_train.py src/evaluate.py`.

## ДЗ 2. Подготовка и восстановление данных

```bash
uv sync --locked
uv run --locked dvc repro prepare
uv run --locked dvc dag
uv run --locked dvc status
```

`dvc repro prepare` скачивает и проверяет CSV, затем собирает `data/processed/winequality.csv`.

* `red` - только красное вино.
* `red-and-white` - красное и белое вино.

После смены варианта в `params.yaml` выполните `dvc repro prepare` снова.

В проекте используется DVC remote `local`. После переключения на `data-v1` или `data-v2` команда `uv run --locked dvc pull` восстановит снимок из хранилища. Команда `uv run --locked dvc push` сохранит текущий снимок в remote.

## ДЗ 3. Трекинг экспериментов

Установка зависимостей и восстановление снимка `data-v2`.

```bash
uv sync --locked
uv run --locked dvc pull prepare
```

На другой машине без локального DVC remote выполните `uv run --locked dvc repro prepare`. Для этого в `params.yaml` используется `dataset_variant: red-and-white`.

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

## ДЗ 4. Автоматизация ML-пайплайна

Из корня репозитория запустите загрузку данных, подготовку, обучение и оценку через DVC.

```bash
uv sync --locked
uv run --locked dvc repro
uv run --locked dvc dag
uv run --locked dvc metrics show
```

Параметры находятся в блоке `model` файла `params.yaml`. Модель сохраняется в `artifacts/pipeline/model.pkl`, а MAE и размеры выборок в `artifacts/pipeline/metrics.json`.

## Датасет

Используется Wine Quality. CSV скачивается напрямую с UCI без токена. 

- [Отчёт по ДЗ 1](reports/hw-1.md)
- [Отчёт по ДЗ 2](reports/hw-2.md)
- [Отчёт по ДЗ 3](reports/hw-3.md)
- [Отчёт по ДЗ 4](reports/hw-4.md)
