# Автотесты The Internet · вариант 9

Десять лабораторных работ на Python, Selenium, pytest и Selene. В наборе 65 проверок по работам и один smoke-тест. Нужен доступ к [учебному стенду](https://the-internet.herokuapp.com/).

[Отчёты и ответы на вопросы](reports/README.md) · [Скриншот всех случаев](reports/results.png) · [HTML последнего прогона](reports/run3.html)

## Запуск в PowerShell

Понадобятся Python 3.10+ и Chrome. Проверено на Python 3.13 и Chrome 159. Selenium Manager подбирает драйвер при первом запуске.

```powershell
py -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python -m pytest -v tests/test_smoke.py
.\.venv\Scripts\python -m pytest -v tests/test_lab05.py
.\.venv\Scripts\python -m pytest -v -n 4 --html=artifacts/report.html --self-contained-html
```

В Linux и macOS замените py на python3, а путь к интерпретатору на .venv/bin/python. Для последовательного запуска уберите `-n 4`. Для проверки повторяемости выполните последнюю команду трижды с разными именами файлов.

## Конфигурация

Переменная | Значение по умолчанию | Назначение
---|---|---
BASE_URL | https://the-internet.herokuapp.com | Адрес стенда
BROWSER | chrome | chrome или firefox
HEADLESS | 1 | Для видимого окна установите 0
TIMEOUT | 10 | Секунды ожидания Selenium и Selene
CHROME_BINARY | не задана | Необязательный путь к Chrome
DOWNLOAD_ROOT | artifacts/downloads | Родительская папка временных каталогов

Пример переключения браузера в PowerShell — `$env:BROWSER = "firefox"`. Для каждого процесса создаётся отдельный браузер, для каждого теста — новая вкладка. В первой работе дополнительно действует неявное ожидание 5 секунд. Имя файла для отправки задаёт UPLOAD в conftest.py.

## Структура

- [tests](tests) — по файлу на работу, номер указан в имени. Параметры дают отдельные строки pytest.
- [pages](pages) — классы форм и действия варианта 9.
- [conftest.py](conftest.py) — конфигурация, фикстуры и обработка ошибок.
- [reports](reports) — отчёты для сдачи. Скачайте HTML и откройте его в браузере, чтобы увидеть статусы, длительности и журналы. При падении теста сохраняется PNG в artifacts/failures и вложение в HTML. Selene дополнительно пишет снимок и исходный HTML в artifacts/selene.
