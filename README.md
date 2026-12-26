<div align="center">

# QA Automation · Jenkins · Selenoid

### Демонстрационный проект автоматизации UI-тестирования на Python

Автотесты веб-приложения **SauceDemo** с использованием Selenium WebDriver и Pytest.  
Поддерживается удалённый запуск браузера через Selenoid и интеграция с Jenkins.

<br>

<img src="https://skillicons.dev/icons?i=python,selenium,docker,jenkins,git,github" alt="Технологии проекта" />

<br><br>

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-test%20framework-0A9EDC?logo=pytest&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-WebDriver-43B02A?logo=selenium&logoColor=white)
![Allure](https://img.shields.io/badge/Allure-Reports-FF6A00?logo=qameta&logoColor=white)
![Jenkins](https://img.shields.io/badge/Jenkins-CI%2FCD-D24939?logo=jenkins&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-browser%20containers-2496ED?logo=docker&logoColor=white)

</div>

---

## О проекте

Проект демонстрирует подход к построению UI-автоматизации на Python: от организации тестового кода и повторного использования Page Object до запуска тестов в CI-среде и получения отчётов.

В качестве тестируемого приложения используется [SauceDemo](https://www.saucedemo.com/).

**Основная задача** — показать полный рабочий процесс автоматизации UI-сценариев с возможностью локального и удалённого запуска браузера.

## Стек технологий

| Технология | Назначение |
|---|---|
| ![Python](https://img.shields.io/badge/-Python-3776AB?logo=python&logoColor=white) **Python** | Язык разработки автотестов |
| ![Pytest](https://img.shields.io/badge/-Pytest-0A9EDC?logo=pytest&logoColor=white) **Pytest** | Запуск тестов, фикстуры и параметризация |
| ![Selenium](https://img.shields.io/badge/-Selenium-43B02A?logo=selenium&logoColor=white) **Selenium WebDriver** | Управление браузером |
| **Page Object Model** | Разделение тестовой логики, страниц и локаторов |
| ![Allure](https://img.shields.io/badge/-Allure-FF6A00?logo=qameta&logoColor=white) **Allure** | Отчёты и вложения по результатам тестирования |
| ![Jenkins](https://img.shields.io/badge/-Jenkins-D24939?logo=jenkins&logoColor=white) **Jenkins** | CI/CD и автоматизация запуска тестов |
| ![Selenoid](https://img.shields.io/badge/-Selenoid-2B2B2B) **Selenoid** | Удалённый запуск браузеров |
| ![Docker](https://img.shields.io/badge/-Docker-2496ED?logo=docker&logoColor=white) **Docker** | Контейнеризация браузерного окружения |
| ![GitHub](https://img.shields.io/badge/-GitHub-181717?logo=github&logoColor=white) **Git / GitHub** | Хранение исходного кода |

## Что реализовано

- UI-автотесты сценариев авторизации и пользовательских действий.
- Проверка успешной авторизации с разными учётными записями.
- Параметризация тестов для повторного использования сценариев.
- Page Object Model и отдельное хранение локаторов.
- Маркировка тестов: Smoke, Regression, E2E.
- Обработка ожидаемых ошибок и пропуск тестов.
- Формирование Allure-отчётов.
- Сбор артефактов выполнения: скриншоты, HTML-код страницы, логи браузера и видео (при соответствующей настройке Selenoid).
- Подготовка к удалённому запуску Chrome через Selenoid.
- Интеграция запуска автотестов с Jenkins.

## Архитектура запуска

```mermaid
flowchart TD
    A[Разработчик / QA-инженер] --> B[GitHub: исходный код]
    B --> C[Jenkins: запуск задания]
    C --> D[Pytest: выполнение тестов]
    D --> E[Selenium WebDriver]
    E --> F[Selenoid]
    F --> G[Docker: контейнер браузера]
    G --> H[SauceDemo]
    D --> I[Allure: результаты и отчёт]
    F --> J[Видео и VNC]
```

**Как проходит выполнение:**

1. Код проекта хранится в GitHub.
2. Jenkins запускает тестовое задание.
3. Pytest собирает тесты и подготавливает фикстуры.
4. Selenium отправляет команды браузеру.
5. При удалённом запуске Selenoid создаёт браузерный контейнер в Docker.
6. Тесты выполняют пользовательские сценарии в SauceDemo.
7. Результаты и диагностические материалы используются для анализа в Allure.

## Структура проекта

```text
qa_automation_jenkins_selenoid_demo/
│
├── page/                   # Page Object и локаторы страниц
├── tests_ui_demo/          # UI-автотесты
├── utils/                  # Вспомогательные функции и Allure-вложения
├── conftest.py             # Общие фикстуры Pytest (если используется в текущей версии)
├── pytest.ini              # Конфигурация Pytest
├── requirements.txt        # Зависимости проекта
└── README.md               # Документация проекта
```

## Установка и запуск

### 1. Клонирование репозитория

```bash
git clone https://github.com/redrepublics/qa_automation_jenkins_selenoid_demo.git
cd qa_automation_jenkins_selenoid_demo
```

### 2. Создание виртуального окружения

**Windows:**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Установка зависимостей

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Запуск тестов

Запустить весь набор:

```bash
pytest
```

Запустить конкретный файл:

```bash
pytest tests_ui_demo/test_login.py
```

Запустить конкретный класс или тест:

```bash
pytest tests_ui_demo/test_login.py::TestSuccess
pytest tests_ui_demo/test_login.py::TestSuccess::test_successful_login
```

> Названия тестов и маркеров можно проверить в исходниках проекта и `pytest.ini`.

## Удалённый запуск через Selenoid

Selenoid позволяет запускать браузеры в Docker-контейнерах на удалённом сервере. Selenium подключается к WebDriver endpoint Selenoid с помощью `webdriver.Remote()`.

Пример настройки:

```python
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

options = Options()
options.add_argument("--window-size=1920,1080")

options.capabilities.update({
    "browserName": "chrome",
    # Укажи версию, которая действительно доступна на Selenoid:
    "browserVersion": "151.0",
    "selenoid:options": {
        "enableVNC": True,
        "enableVideo": True
    }
})

driver = webdriver.Remote(
    command_executor="https://<USER>:<PASSWORD>@<SELENOID_HOST>/wd/hub",
    options=options
)
```

**Важно:**
- `browserVersion` должна соответствовать версии браузера, доступной на Selenoid.
- Адрес сервера и учётные данные не следует хранить в открытом виде в репозитории. Используй переменные окружения или Credentials Jenkins.
- Для локального запуска можно использовать `webdriver.Chrome()`, если Chrome установлен на машине.

## Allure-отчётность

Allure помогает анализировать результаты выполнения тестов и диагностировать ошибки.

В проекте предусмотрено добавление материалов к результатам тестов:

- скриншот страницы;
- исходный HTML страницы;
- логи браузера;
- видео выполнения (если включена запись на Selenoid).

Для запуска с сохранением результатов Allure:

```bash
pytest --alluredir=allure-results
```

Для просмотра отчёта при установленном Allure Commandline:

```bash
allure serve allure-results
```

## Jenkins и CI/CD

Проект предназначен для интеграции с Jenkins, чтобы запускать UI-автотесты в рамках CI-процесса.

Пример последовательности этапов:

```mermaid
flowchart LR
    A[Checkout] --> B[Установка Python и зависимостей]
    B --> C[Запуск Pytest]
    C --> D[Сохранение Allure Results]
    D --> E[Публикация Allure Report]
```

Для удалённого запуска Jenkins должен иметь сетевой доступ к Selenoid. Параметры подключения и секреты рекомендуется хранить в Jenkins Credentials или переменных окружения.

## Навыки, которые демонстрирует проект

<div align="center">

<img src="https://skillicons.dev/icons?i=python,selenium,docker,jenkins,git,github&perline=6" alt="Python, Selenium, Docker, Jenkins, Git, GitHub" />

</div>

- Разработка UI-автотестов на Python.
- Работа с Pytest: фикстуры, параметризация, маркеры.
- Автоматизация браузера с Selenium WebDriver.
- Применение Page Object Model.
- Удалённый запуск браузеров через Selenium Remote WebDriver и Selenoid.
- Работа с Docker-контейнерами на уровне тестового окружения.
- Интеграция автоматизации в Jenkins CI/CD.
- Подготовка Allure-отчётов и сбор артефактов для анализа падений.
- Работа с Git и GitHub.

## Полезные ссылки

- [Репозиторий проекта](https://github.com/redrepublics/qa_automation_jenkins_selenoid_demo)
- [SauceDemo — тестовое приложение](https://www.saucedemo.com/)
- [Документация Pytest](https://docs.pytest.org/)
- [Документация Selenium](https://www.selenium.dev/documentation/)
- [Документация Allure](https://allurereport.org/docs/)
- [Документация Jenkins](https://www.jenkins.io/doc/)
- [Selenoid](https://aerokube.com/selenoid/)

---

<div align="center">

**Проект для демонстрации навыков QA Automation Engineering**

</div>
