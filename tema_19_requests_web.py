# -*- coding: utf-8 -*-
"""
Тема 19. Робота з web-документами за допомогою Python.
Практичне заняття: HTTP-запит GET, статус-код, заголовки, HTML-код сторінки.
"""
import requests

# === Вправа 1. Виконання GET-запиту до сайту example.com ===
response = requests.get("https://example.com", timeout=10)

# === Вправа 2. Статус-код та заголовки відповіді ===
print("Статус-код:", response.status_code)
print("\nЗаголовки відповіді:")
for key, value in response.headers.items():
    print(f"  {key}: {value}")

# === Вправа 3. Виведення HTML-коду сторінки ===
html = response.text
print(f"\nЗагальна довжина HTML-документа: {len(html)} символів")
print("\nПерші 600 символів HTML-коду сторінки:")
print(html[:600])
