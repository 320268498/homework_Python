# Урок 10. Документирование кода и отчёты Allure

Автотесты на **Python + Selenium + pytest**, построенные по паттерну
**Page Object**. Код основан на домашнем задании урока 7 (`lesson_07`)
и дополнен:

- docstring-документацией и аннотациями типов для всех классов и методов страниц;
- разметкой **Allure**: шаги (`allure.step`) для действий и проверок,
  а также декораторы `@allure.title`, `@allure.description`,
  `@allure.feature`, `@allure.severity` у каждого теста.

## Что проверяют тесты

| Тест | Сайт | Браузер | Что проверяется |
|------|------|---------|-----------------|
| `test_calculator.py::test_slow_calculator` | [Slow calculator](https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html) | Chrome | При задержке 45 с выражение `7 + 8` даёт результат `15` |
| `test_shop.py::test_shop_total` | [saucedemo.com](https://www.saucedemo.com/) | Firefox | В корзине три выбранных товара, итоговая сумма — `Total: $58.29` |

## Структура проекта

```text
lesson_10/
├── pages/                    # Классы Page Object
│   ├── __init__.py
│   ├── calculator_page.py    # Страница медленного калькулятора
│   ├── login_page.py         # Страница авторизации магазина
│   ├── main_page.py          # Каталог товаров
│   ├── cart_page.py          # Корзина
│   └── checkout_page.py      # Оформление заказа
├── test_calculator.py        # Тест калькулятора
├── test_shop.py              # Тест интернет-магазина
├── requirements.txt          # Зависимости
├── .gitignore
└── README.md
```

## Установка

1. Установите Python 3.9+ и браузеры **Google Chrome** и **Mozilla Firefox**
   (драйверы Selenium 4.6+ скачивает автоматически через Selenium Manager).
2. Установите зависимости:

   ```bash
   pip install -r lesson_10/requirements.txt
   ```

   (если вы уже находитесь в папке `lesson_10` — `pip install -r requirements.txt`).

3. Установите **Allure CLI** — он нужен для просмотра отчёта.
   Для его работы требуется **Java 8+** (переменная `JAVA_HOME`).
   Способы установки (подробнее — в
   [официальной документации](https://allurereport.org/docs/install/)):

   - Windows: `scoop install allure`
   - macOS: `brew install allure`
   - любая ОС через Node.js: `npm install -g allure-commandline`

   Проверка: `allure --version`.

## Запуск тестов с формированием результатов Allure

Из корня репозитория:

```bash
pytest lesson_10 --alluredir=allure-results
```

Результаты прогона (JSON-файлы) появятся в папке `allure-results`.

## Просмотр отчёта

Вариант 1 — сгенерировать отчёт и сразу открыть его во временном сервере:

```bash
allure serve allure-results
```

Вариант 2 — сгенерировать статический отчёт в папку и открыть его:

```bash
allure generate allure-results -o allure-report --clean
allure open allure-report
```

## Примечания

- Папки `allure-results/` и `allure-report/` создаются при каждом запуске
  и **не добавляются в репозиторий** (они указаны в `.gitignore`).
- Тест калькулятора выполняется около 45 секунд из-за заданной задержки.
