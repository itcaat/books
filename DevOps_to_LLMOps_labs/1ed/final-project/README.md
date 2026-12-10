# Из DevOps в LLMOps — финальный учебный стенд
Python 3.10+. Стандартная библиотека, без GPU, ключей и внешних зависимостей.

```bash
python -m unittest discover -v
python ops_assistant.py '504 gateway' --namespace lab
python ops_assistant.py '504' --namespace prod
python ops_assistant.py 'unknown signal'
```

Fixture model возвращает текст найденного документа. Это НЕ настоящая LLM и не оценка её качества. Инструмент Kubernetes симулирован. Запуск настоящей локальной модели опционален (Ollama с заранее загруженной совместимой моделью либо локальный vLLM; только loopback HTTP):

```bash
export BASE_URL=http://127.0.0.1:11434/v1
export MODEL=YOUR_INSTALLED_MODEL
python ops_assistant.py '504 gateway' --live
```

Для `--live` модель должна вернуть JSON по контракту; если не справляется, стенд отказывается от ответа. Реальная модель и совместимость endpoint не проверены в среде сборки. Никаких изменяющих действий, доступа к реальным кластерам или production-секретам. В учебной реализации поиск лексический; расширение до pgvector описано в книге. Локальный вывод показывает только ID документов и этапы, не полный приватный контекст. Не воспринимайте лабораторный код как готовую production-систему.

## HTTP-режим и эксплуатация
```bash
python server.py --port 8080
# В другом терминале:
curl http://127.0.0.1:8080/health
curl -H 'Content-Type: application/json' -d '{"question":"504 gateway","namespace":"lab"}' http://127.0.0.1:8080/ask
curl http://127.0.0.1:8080/metrics
```
HTTP-режим использует упрощённые readiness, admission control (не более 4 одновременных обработок) и счётчики результатов. Это лабораторный сервер без SSO, TLS, полного ограничения входящих соединений, промышленного health check и долгосрочного хранилища. Не публикуйте его наружу. Файл Dockerfile и манифест Deployment/Service — шаблоны для изолированной тестовой среды, не запускались при подготовке книги. Для контейнера публикуйте порт только на loopback: `docker run --rm -p 127.0.0.1:8080:8080 llmops-lab:dev` после `docker build -t llmops-lab:dev .`. Kubernetes-манифест не создаёт Ingress и не подключается к API реального кластера.
