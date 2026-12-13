# Task 6 - статический анализ и CI

Требуются Python 3.12 и Java 25 в PATH. Сервер для системных тестов запускается автоматически из `server/`, порт 7000 должен быть свободен.

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements-dev.txt
.venv\Scripts\python scripts/checks.py
.venv\Scripts\python scripts/analyze_tests.py
```

На Linux используйте `.venv/bin/python`. В ограниченной среде Windows, если stevedore не может записать кэш в профиль пользователя, перед проверками задайте `$env:LOCALAPPDATA=(Join-Path $PWD '.cache')`.

`reports/factual.md` - фактические результаты локальной цепочки, `reports/tests-analysis.md` - дополнительное обследование тестов, `reports/analytical.md` - объяснения изменений. GitHub Actions запускает те же команды на push/pull_request, публикует основной отчёт в Summary и все отчёты как artifact `analysis-report`. Ненулевой код любой основной проверки делает workflow неуспешным.

Для сдачи загрузите проект в публичный GitHub-репозиторий, внесите его настоящий URL в GitHubURL.txt и дождитесь успешного Actions. Локальные результаты не являются подтверждением запуска Actions.
