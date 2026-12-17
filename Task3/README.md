# Задание 3. Kubernetes

Внешний Service принимает запросы на порту 8081. Nginx пересылает их во внутренний Service `backend`. Backend работает в двух репликах и возвращает имя пода, который обработал запрос.

## Запуск

Нужны работающий Docker, Minikube и `kubectl`. Если Minikube ещё не установлен, на macOS можно выполнить `brew install minikube`. Дальше команды из корня репозитория.

```sh
minikube start -p task3 --driver=docker --cpus=2 --memory=1800m
kubectl --context task3 apply -k Task3
kubectl --context task3 rollout status deployment/backend --timeout=120s
kubectl --context task3 rollout status deployment/frontend --timeout=120s
```

Для внешнего IP откройте второй терминал и оставьте туннель запущенным. [Документация Minikube](https://minikube.sigs.k8s.io/docs/handbook/accessing/#using-minikube-tunnel)

```sh
minikube tunnel -p task3
```

## Проверка

```sh
kubectl --context task3 get deployments,services
kubectl --context task3 get pods -l app=backend
kubectl --context task3 wait --for='jsonpath={.status.loadBalancer.ingress}' service/frontend --timeout=60s
frontend_ip=$(kubectl --context task3 get service frontend -o jsonpath='{.status.loadBalancer.ingress[0].ip}')
curl -fsS "http://${frontend_ip}:8081/"
```

У backend должно быть две готовые реплики. В ответе `curl` будет имя одного из этих подов.

## Результаты проверки

В Minikube запущены две реплики backend и одна реплика frontend. Через туннель frontend доступен с хоста по адресу `127.0.0.1:8081`.

![Состояние развёртываний, сервисов и подов в Minikube](screenshots/01-kubernetes.png)

Из пяти запросов к frontend три обработал под с суффиксом `dfdxs`, ещё два — под с суффиксом `mj2vq`.

![Ответы обеих реплик backend на запросы через frontend](screenshots/02-requests.png)

## Остановка

После проверки остановите туннель через Ctrl+C и удалите учебный кластер.

```sh
minikube delete -p task3
```
