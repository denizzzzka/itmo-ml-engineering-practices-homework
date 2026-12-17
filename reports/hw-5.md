# ДЗ 5. CI для ML-проекта

## Проверки и обучение

`lint` проверяет код и форматирование через Ruff. `test` проверяет подготовленные данные `data-v2` и короткое обучение с оценкой модели. `smoke-train` запускается только после успеха обоих.

Как выглядит на Gitlab:

![pipeline](assets/hw-5/pipeline.png)

## Эксперимент в GitLab

`smoke-train` отправляет параметры, MAE, файлы и ссылку на задачу CI в эксперимент `wine-quality-hw5`. Для подключения используются переменные `MLFLOW_TRACKING_URI` и `MLFLOW_TRACKING_TOKEN`.

Тут виден список runs (тут их 2, хотя по сути их было 3, так как один из них использовал для registry версии 0.1.0)

![runs](assets/hw-5/runs.png)

## Версия модели 0.1.0

В Model Registry зарегистрирована `wine-quality-rf` версии `0.1.0`. Модель предсказывает `quality` для Wine Quality `data-v2` с красным и белым вином. 

Случайный лес с 500 деревьями, глубиной 4 и seed 42 дал MAE `0.5006` (выяснилось на прошлом этапе домашнего задания, когда проверял пересчет стадии при изменении параметров, оказалось что глубина 4 дает лучший результат из полученных).

![model_registry](assets/hw-5/model_registry.png)

![model_metrics](assets/hw-5/model_metrics.png)

![model_artifacts](assets/hw-5/model_artifacts.png)
