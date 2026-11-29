# Данные Wine Quality

Источник — UCI Wine Quality. Авторы — P. Cortez, A. Cerdeira, F. Almeida, T. Matos и J. Reis (2009). Лицензия CC BY 4.0. [Карточка датасета](https://archive.ics.uci.edu/dataset/186/wine%2Bquality), [описание переменных у UCI](https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality/winequality.names).

| Версия | `dataset_variant` | Файлы в `data/raw/` | Строк в подготовленном CSV |
| --- | --- | --- | ---: |
| `data-v1` | `red` | `winequality-red.csv` | 1 599 |
| `data-v2` | `red-and-white` | `winequality-red.csv`, `winequality-white.csv` | 6 497 |

Исходные файлы загружаются с UCI и проверяются по SHA-256. Этап `prepare` проверяет порядок и названия столбцов, объединяет строки в порядке файлов и сохраняет таблицу с разделителем `,` в `data/processed/winequality.csv`. Названия приведены к нижнему регистру, пробелы заменены подчёркиваниями. Все строки, включая повторы, сохраняются.

| Столбец | Что измеряет |
| --- | --- |
| `fixed_acidity` | Нелетучая кислотность |
| `volatile_acidity` | Летучая кислотность |
| `citric_acid` | Содержание лимонной кислоты |
| `residual_sugar` | Остаточный сахар |
| `chlorides` | Содержание хлоридов |
| `free_sulfur_dioxide` | Свободный диоксид серы |
| `total_sulfur_dioxide` | Общий диоксид серы |
| `density` | Плотность |
| `ph` | pH |
| `sulphates` | Содержание сульфатов |
| `alcohol` | Содержание алкоголя |
| `quality` | Целевая переменная, оценка качества по шкале от 0 до 10 |
