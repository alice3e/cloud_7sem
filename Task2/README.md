# Задание 2. Docker

Сделал небольшое приложение для заметок. В одном контейнере крутится API на Flask, в другом - постгрес.

API ходит в базу по имени сервиса `db` внутри сети Docker. Данные постгреса вынес в отдельный том `pgdata`, чтобы они сохранялись при пересоздании контейнера.

## Запуск

```sh
cd Task2
docker-compose up --build --wait
```

## Проверка

Добавляем заметку и запрашиваем список через API.

```sh
curl --json '{"text":"First note"}' localhost:8080/notes
curl localhost:8080/notes
```

Заодно смотрим, что записалось в таблицу `notes`.

```sh
docker-compose exec db psql -U notes -c 'TABLE notes'
```

![Заметка в ответе API и в базе](screenshots/01-notes-api.png)

Перезапускаем оба контейнера.

```sh
docker-compose restart
```

Через пару секунд снова запрашиваем список. Заметка осталась, `id` тот же.

```sh
curl localhost:8080/notes
```

![Та же заметка после перезапуска](screenshots/02-persistence.png)

## Остановка

```sh
docker-compose down
```
