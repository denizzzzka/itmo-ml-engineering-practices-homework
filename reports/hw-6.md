# ДЗ 6. Документация проекта

Сайт сделан на Quarto 1.11.9. Исходники страниц находятся в `docs/`. Для сборки сайта из корня проекта используется следующая команда.

```bash
quarto render docs
```

![Сборка сайта](assets/hw-6/quatro_render.png)

В GitLab CI добавлено задание `publish-docs`, которое собирает сайт в контейнере с Quarto и публикует его через GitLab Pages.

## Страницы сайта

[Главная страница](https://itmo-ml-engineering-practices-homework-e37cd3.gitlab.io/) с описанием задачи и датасета.

![Главная страница](assets/hw-6/home.png)

[Установка и запуск](https://itmo-ml-engineering-practices-homework-e37cd3.gitlab.io/getting-started.html) с командами установки зависимостей, обучения и проверки кода.

![Установка и запуск](assets/hw-6/started.png)

[Страница результатов](https://itmo-ml-engineering-practices-homework-e37cd3.gitlab.io/results.html) таблица из ДЗ 3 дополнена результатом ДЗ 4. График сравнивает MAE всех четырёх вариантов.

![Таблица и график на странице результатов](assets/hw-6/results.png)
