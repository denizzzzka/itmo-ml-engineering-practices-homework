# ДЗ 2. Версионирование данных с DVC

Пайплайн состоит из `get_data` и `prepare`. Первый этап скачивает CSV с UCI и проверяет SHA-256. Второй проверяет названия и порядок столбцов, объединяет строки и сохраняет таблицу в `data/processed/winequality.csv`. Локальный remote `local` расположен рядом с репозиторием.

![dag_remote_status](assets/hw-2/dag_remote_status.png)

