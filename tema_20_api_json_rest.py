# -*- coding: utf-8 -*-
"""
Тема 20. Робота з API: JSON та REST.
Практичне заняття: GET-запит до публічного API, парсинг JSON-відповіді,
витягнення окремих полів.

Використано безкоштовний публічний API Open-Meteo (аналог OpenWeather
з методички), що не потребує реєстрації та API-ключа.
"""
import json
import requests

# === Вправа 1. GET-запит до публічного API ===
# Крок 1: геокодинг — отримання координат міста за назвою
geo_url = "https://geocoding-api.open-meteo.com/v1/search"
geo_params = {"name": "Kyiv", "count": 1, "language": "uk", "format": "json"}
geo_resp = requests.get(geo_url, params=geo_params, timeout=10)
city = geo_resp.json()["results"][0]
lat, lon = city["latitude"], city["longitude"]
print(f"Знайдено місто: {city.get('name')}, координати: lat={lat}, lon={lon}")

# Крок 2: запит поточної погоди для отриманих координат
weather_url = "https://api.open-meteo.com/v1/forecast"
weather_params = {"latitude": lat, "longitude": lon, "current_weather": "true"}
response = requests.get(weather_url, params=weather_params, timeout=10)
print("Статус-код:", response.status_code)

# === Вправа 2. Виведення JSON-відповіді ===
data = response.json()
print("\nJSON-відповідь:")
print(json.dumps(data, indent=2, ensure_ascii=False))

# === Вправа 3. Витягнення окремих полів (температура, місто) ===
temperature = data["current_weather"]["temperature"]
windspeed = data["current_weather"]["windspeed"]
time_ = data["current_weather"]["time"]

print(f"\nМісто: {city.get('name')}")
print(f"Температура повітря: {temperature} °C")
print(f"Швидкість вітру: {windspeed} км/год")
print(f"Час вимірювання: {time_}")
