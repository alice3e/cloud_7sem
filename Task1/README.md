# Задание 1. Hello World на облачной ВМ

## Виртуальная машина в Yandex Cloud

Для сайта создана ВМ `vm-task-1` с Ubuntu 24.04 в зоне `ru-central1-e`. На втором снимке виден статус `Running`. Публичный IP динамический, поэтому после остановки и повторного запуска ВМ нужно проверить адрес в консоли.

| 1. Создание ВМ и выбор образа Ubuntu | 2. Обзор запущенной ВМ |
| --- | --- |
| [![Параметры создания vm-task-1](screenshots/01-vm-creation.png)](screenshots/01-vm-creation.png) | [![Статус и сетевые параметры vm-task-1](screenshots/02-vm-overview.png)](screenshots/02-vm-overview.png) |

## Установка Nginx и проверка сайта

Нужны Ansible на ноутбуке и облачная ВМ с Ubuntu 24.04, публичным IP и SSH-пользователем с правом `sudo`. На ВМ должны быть доступны TCP-порты 22 для SSH и 80 для сайта.

Из корня репозитория запустите команду, подставив свои IP, имя пользователя и путь к ключу. Запятую после IP оставьте. [Параметры Ansible](https://docs.ansible.com/projects/ansible/latest/ansible-playbook.html)

```sh
ansible-playbook -i '203.0.113.10,' -u ubuntu \
  --private-key ~/.ssh/cloud_ed25519 Task1/playbook.yml
```

Для проверки откройте `http://<публичный-IP>/` в браузере или выполните `curl -fsS http://203.0.113.10/` со своим IP. Страница должна показать **Hello World**. Для сдачи приложите ссылку на неё.
