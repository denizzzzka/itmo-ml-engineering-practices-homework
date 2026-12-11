# ДЗ 4. Автоматизация ML-пайплайна

Пайплайн DVC собирает данные Wine Quality, обучает модель и считает MAE на отложенной выборке. 

## Граф и файлы

| Этап | Результат |
| --- | --- |
| `get_data` | Скачивает CSV с UCI и проверяет хеши. Исходники сохраняются в `data/raw/`. |
| `prepare` | Объединяет данные и создаёт `data/processed/winequality.csv`. |
| `train` | Обучает `RandomForestRegressor` на train и сохраняет `artifacts/pipeline/model.pkl`. |
| `evaluate` | Использует подготовленную таблицу и сохранённую модель, считает MAE на test и пишет `artifacts/pipeline/metrics.json`. |


![dag](assets/hw-4/dag.png)


## Запуск и пересчёт


Первый `dvc repro`, первые 2 стадии уже были в проекте на прошлых дз, поэтому скипнулись, остальные отработали

![first-run](assets/hw-4/first-run.png)


Глубина меняется на 4 в `params.yaml`, 2 последние стадии зависсимые от этого параметра пересчитываются

![parameter-change](assets/hw-4/parameter-change.png)

Возвращаем прежнюю глубину, все стадии уже запускались, поэтому первые 2 скипуются, остальные из кэша

![cache](assets/hw-4/cache.png)
