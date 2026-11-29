# ДЗ 1. Воспроизводимый ML-проект

В чистой рабочей копии зависимости установились из `uv.lock` командой `uv sync --locked`. Загрузчик получил исходный CSV и проверил его SHA-256.

![data_download](assets/hw-1/data_download.png)

Оба хука pre-commit прошли проверку Python-файлов.

![hooks](assets/hw-1/hooks.png)


Для регрессии по `quality` использован `RandomForestRegressor` на 500 деревьях. При разбиении одинаковые наборы признаков оставались в одной выборке. С seed 42 в соотношении 4 к 1, получилось 1 277 строк в train и 322 в test.

Тестовая MAE составила 0.5007. Один запуск создал `artifacts/model.pkl` и `artifacts/metrics.json`. Повторный запуск дал тот же результат.

![train_test](assets/hw-1/train_test.png)
