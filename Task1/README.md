# Задание 1. Виртуальная машина в облаке

Для первого задания выбрал Yandex Cloud. Создал ВМ `vm-task-1` с Ubuntu 24.04 и публичным IP.

Для настройки написал [плейбук на Ansible](playbook.yml). Он ставит nginx, кладёт страницу с Hello World в `/var/www/html` и проверяет, что она открывается.

## Создание ВМ

| Выбор образа Ubuntu | Запущенная ВМ |
| --- | --- |
| [![Создание ВМ](screenshots/01-vm-creation.png)](screenshots/01-vm-creation.png) | [![ВМ в консоли Yandex Cloud](screenshots/02-vm-overview.png)](screenshots/02-vm-overview.png) |

## Запуск

Из корня репозитория запускаем плейбук. IP, логин и путь к ключу подставляем свои. Запятую после IP оставляем.

```sh
ansible-playbook -i '203.0.113.10,' -u ubuntu \
  --private-key ~/.ssh/cloud_ed25519 Task1/playbook.yml
```

## Проверка

```sh
curl http://203.0.113.10
```

Можно просто открыть адрес ВМ в браузере. На странице должно быть написано Hello World.

У меня IP динамический, поэтому после остановки и повторного запуска ВМ адрес может поменяться.
