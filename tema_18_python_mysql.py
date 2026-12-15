# -*- coding: utf-8 -*-
"""
Тема 18. Взаємодiя Python з MySQL.
Практичне заняття: підключення до MySQL через Python та виконання запиту.

Потребує встановленого та запущеного сервера MySQL і бібліотеки
mysql-connector-python (встановлюється командою:
    pip install mysql-connector-python
).

Пароль НЕ зберігається у коді (щоб файл можна було безпечно публікувати
на GitHub) — він вводиться під час запуску і не відображається на екрані.
"""
import getpass
import mysql.connector

# === Завдання 2 / Вправа 2. Створення з'єднання ===
db_password = getpass.getpass("Введіть пароль користувача root MySQL: ")

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password=db_password,
    database="company",
)
cursor = connection.cursor()
print("З'єднання встановлено:", connection.is_connected())

# Підготовка таблиці employees та тестових даних
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id       INT AUTO_INCREMENT PRIMARY KEY,
    name     VARCHAR(50),
    position VARCHAR(50),
    salary   DECIMAL(10,2)
)
""")
cursor.execute("SELECT COUNT(*) FROM employees")
if cursor.fetchone()[0] == 0:
    cursor.executemany(
        "INSERT INTO employees (name, position, salary) VALUES (%s, %s, %s)",
        [
            ("Іван Шевченко", "Розробник", 25000),
            ("Марія Гончар", "Аналітик", 22000),
            ("Петро Савчук", "Менеджер проєкту", 30000),
            ("Олена Кравець", "Тестувальник", 18000),
            ("Дмитро Литвин", "DevOps-інженер", 27000),
        ],
    )
    connection.commit()

# === Завдання 3 / Вправа 3-4. Виконання запиту SELECT * FROM employees ===
cursor.execute("SELECT * FROM employees")
rows = cursor.fetchall()
print(f"{'id':<4}{'name':<18}{'position':<20}{'salary':<10}")
for row in rows:
    print(f"{row[0]:<4}{row[1]:<18}{row[2]:<20}{row[3]:<10.2f}")
print(f"\nОтримано рядкiв: {len(rows)}")

cursor.close()
connection.close()
