# Задание 1. Hello World на облачной ВМ

Нужны Ansible на ноутбуке и облачная ВМ с Ubuntu 24.04, публичным IP и SSH-пользователем с правом `sudo`. На ВМ должны быть доступны TCP-порты 22 для SSH и 80 для сайта.

Из корня репозитория запустите команду, подставив свои IP, имя пользователя и путь к ключу. Запятую после IP оставьте. [Параметры Ansible](https://docs.ansible.com/projects/ansible/latest/ansible-playbook.html)

```sh
ansible-playbook -i '203.0.113.10,' -u ubuntu \
  --private-key ~/.ssh/cloud_ed25519 Task1/playbook.yml
```

Для проверки откройте `http://<публичный-IP>/` в браузере или выполните `curl -fsS http://203.0.113.10/` со своим IP. Страница должна показать **Hello World**. Для сдачи приложите ссылку на неё.
