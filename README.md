# itmo-ml-engineering-practices-homework

ДЗ 1–6.

## Установка и обучение

Должен быть установленный uv. Из корня репозитория выполните следующие команды.

```bash
uv sync --locked
uv run --locked dvc repro
uv run --locked dvc metrics show
```

DVC скачает и подготовит данные, обучит модель и посчитает MAE.
Параметры находятся в `params.yaml`. Модель сохраняется в
`artifacts/pipeline/model.pkl`, метрики - в
`artifacts/pipeline/metrics.json`.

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

## ДЗ 5. CI для ML-проекта

[Последний успешный пайплайн `main`](https://gitlab.com/denizzzzka/itmo-ml-engineering-practices-homework/-/pipelines/3217904529).

`lint` проверяет код и форматирование. `test` проверяет данные `data-v2`, разбиение и короткое обучение. `smoke-train` запускает DVC-пайплайн после обеих проверок.

Для локальной проверки из корня репозитория запустите те же команды с Python 3.13.

```bash
uv sync --locked
uv run --locked ruff check src tests
uv run --locked ruff format --check src tests
uv run --locked dvc repro prepare
uv run --locked python -m pytest -q
uv run --locked dvc repro
```

`smoke-train` сохраняет модель и метрики в эксперименте `wine-quality-hw5`. Адрес и токен MLflow берутся из переменных GitLab CI/CD `MLFLOW_TRACKING_URI` и `MLFLOW_TRACKING_TOKEN`. Файл `artifacts/pipeline/metrics.json` можно скачать со страницы [последнего задания `smoke-train`](https://gitlab.com/denizzzzka/itmo-ml-engineering-practices-homework/-/jobs/19115640678).

В GitLab Model Registry зарегистрирована модель `wine-quality-rf` версии `0.1.0`. Она обучена на снимке Wine Quality `data-v2` с красным и белым вином. MAE на отложенной выборке составила `0.5006`.

## ДЗ 6. Документация проекта

[Сайт Wine Quality](https://itmo-ml-engineering-practices-homework-e37cd3.gitlab.io/).

После установки [Quarto 1.11.9](https://github.com/quarto-dev/quarto-cli/releases/tag/v1.11.9) сайт можно собрать из корня проекта.

```bash
quarto render docs
```

В GitLab CI сайт собирается и публикуется через задание [`publish-docs`](https://gitlab.com/denizzzzka/itmo-ml-engineering-practices-homework/-/jobs/19115640679).

![Главная страница сайта](reports/assets/hw-6/home.png)

## Датасет

Используется Wine Quality. CSV скачивается напрямую с UCI без токена. 

- [Отчёт по ДЗ 1](reports/hw-1.md)
- [Отчёт по ДЗ 2](reports/hw-2.md)
- [Отчёт по ДЗ 3](reports/hw-3.md)
- [Отчёт по ДЗ 4](reports/hw-4.md)
- [Отчёт по ДЗ 5](reports/hw-5.md)
- [Отчёт по ДЗ 6](reports/hw-6.md)
