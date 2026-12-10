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
