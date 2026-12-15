# Алгоритмізація та програмування — Практичні роботи №16–20

Репозиторій містить виконані практичні (лабораторні) роботи з дисципліни
**«Алгоритмізація та програмування»**: автоматизація Excel засобами Python,
основи MySQL та взаємодія Python з базами даних, робота з веб-документами
та REST API.

Виконав: курсант 3-го курсу ННІ4-24-301кб Паламарчук М. Д.

## Зміст репозиторію

| Файл | Тема | Опис |
|---|---|---|
| `tema_16_excel_pandas.py` | №16. Автоматизація роботи з Excel за допомогою Python | Завантаження, обробка (заповнення пропусків) та збереження Excel-даних через `pandas` і `openpyxl` |
| `tema_17_mysql_basics.sql` | №17. Основи MySQL | Створення бази даних, таблиці `users`, вставлення записів, вибірка за умовою |
| `tema_18_python_mysql.py` | №18. Взаємодія Python з MySQL | Підключення до MySQL із Python (`mysql-connector-python`) та виконання запиту `SELECT` |
| `tema_19_requests_web.py` | №19. Робота з web-документами за допомогою Python | HTTP GET-запит, статус-код, заголовки та HTML-код сторінки (бібліотека `requests`) |
| `tema_20_api_json_rest.py` | №20. Робота з API: JSON та REST | GET-запит до публічного REST API, парсинг JSON-відповіді, витягнення полів |
| `Тема 16–20 - Звіт.docx` | — | Оформлені звіти з умовами завдань, кодом і результатами виконання (скріншоти) |

## Вимоги

- Python 3.10+
- MySQL Server 8.x (лише для тем №17 та №18)

## Встановлення залежностей

```powershell
pip install pandas openpyxl requests mysql-connector-python
```

## Запуск

### Тема 16 — Excel + pandas
Повністю самодостатній, нічого додатково налаштовувати не треба:
```powershell
python tema_16_excel_pandas.py
```

### Тема 17 — Основи MySQL
Виконати вміст `tema_17_mysql_basics.sql` у MySQL Workbench (чи консолі `mysql`):
`File → Open SQL Script... → tema_17_mysql_basics.sql → Execute (⚡)`.

### Тема 18 — Python + MySQL
Перед першим запуском потрібно один раз створити базу даних `company`
(скрипт створює лише таблицю `employees`, саму базу — ні):
```sql
CREATE DATABASE IF NOT EXISTS company;
```
Після цього:
```powershell
python tema_18_python_mysql.py
```
Скрипт запитає пароль користувача `root` під час запуску (введення приховане) —
пароль ніде в коді не зберігається.

### Тема 19 — requests
```powershell
python tema_19_requests_web.py
```

### Тема 20 — REST API / JSON
```powershell
python tema_20_api_json_rest.py
```
Використано безкоштовний публічний API [Open-Meteo](https://open-meteo.com/)
(без реєстрації та API-ключа) як аналог OpenWeather із методички.
