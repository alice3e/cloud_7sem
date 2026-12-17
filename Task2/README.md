# Задание 2. Основы контейнеризации

Flask принимает запросы на порту 8080 и хранит заметки в PostgreSQL.
API обращается к базе по имени `db` внутри сети Compose.

## Запуск

```sh
cd Task2
docker compose up --build --wait
```

Для отдельной утилиты Compose используйте `docker-compose` вместо `docker compose`.

## Проверка

Создайте заметку и прочитайте список из базы через API.

```sh
curl -fsS http://127.0.0.1:8080/notes \
  -H 'Content-Type: application/json' \
  -d '{"text":"Первая заметка"}'
curl -fsS http://127.0.0.1:8080/notes
```

Пересоздайте оба контейнера. В ответе должна остаться заметка с тем же `id`.

```sh
docker compose up --force-recreate --wait
curl -fsS http://127.0.0.1:8080/notes
```

`docker compose down` останавливает систему и сохраняет данные в томе `pgdata`.

## Результаты проверки

Заметка `First note`, созданная через API, появилась в таблице `notes` с идентификатором `1`.

![Создание заметки через API и чтение из PostgreSQL](screenshots/01-notes-api.png)

После перезапуска обоих контейнеров API и PostgreSQL вернули ту же запись.

![Проверка заметки после docker-compose restart](screenshots/02-persistence.png)
