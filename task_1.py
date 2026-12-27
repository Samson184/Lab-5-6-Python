import requests
import json
import csv

# Основні параметри програми
COUNTRY = "ua"
INDICATOR = "FP.CPI.TOTL.ZG"
DATE_RANGE = "1991:2019"
URL = (
    f"https://api.worldbank.org/v2/country/{COUNTRY}/"
    f"indicator/{INDICATOR}?date={DATE_RANGE}&format=json&per_page=100"
)
JSON_FILE = "inflation_ukraine.json"
CSV_FILE = "inflation_ukraine.csv"


# Одержання та перевірка даних через API Світового банку
def get_data(url):
    try:
        response = requests.get(url, timeout=15)
    except requests.RequestException as e:
        print("Помилка HTTP-запиту:", e)
        return None

    if response.status_code != 200:
        print("Помилка отримання даних:", response.status_code)
        return None

    try:
        data = response.json()
    except ValueError:
        print("Помилка: некоректна JSON-відповідь від сервера.")
        return None

    if not isinstance(data, list) or len(data) < 2 or not data[1]:
        print("Помилка: отримано порожні або некоректні дані.")
        return None

    print("Дані успішно отримано.")
    return data


# Збереження даних у JSON-файл
def save_json(data, filename):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)
        print(f"Створено файл {filename}")
        return True
    except OSError as e:
        print("Помилка запису JSON-файлу:", e)
        return False


# Перетворення JSON-даних і збереження у CSV-файл
def save_csv(data, filename):
    csv_data = []
    for item in data[1]:
        if item.get("value") is not None:
            csv_data.append([
                item["country"]["value"],
                item["date"],
                item["value"]
            ])

    if not csv_data:
        print("Помилка: немає даних зі значеннями для запису в CSV.")
        return False

    try:
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Country", "Year", "Inflation (%)"])
            writer.writerows(csv_data)
        print(f"Створено файл {filename}")
        return True
    except OSError as e:
        print("Помилка запису CSV-файлу:", e)
        return False


# Виведення змісту JSON та CSV файлів на екран
def show_results(json_file, csv_file):
    try:
        with open(json_file, "r", encoding="utf-8") as file:
            json_content = json.load(file)
        print("\nЗміст JSON (перші 5 записів):")
        print("-" * 50)
        for item in json_content[1][:5]:
            print(json.dumps(item, ensure_ascii=False, indent=4))
    except (OSError, ValueError) as e:
        print("Помилка читання JSON-файлу:", e)

    try:
        with open(csv_file, "r", encoding="utf-8") as file:
            print("\nЗміст CSV:")
            print("-" * 50)
            print(file.read().strip())
    except OSError as e:
        print("Помилка читання CSV-файлу:", e)


# Основний запуск програми
data = get_data(URL)
if data is not None:
    json_ok = save_json(data, JSON_FILE)
    csv_ok = save_csv(data, CSV_FILE)
    if json_ok and csv_ok:
        show_results(JSON_FILE, CSV_FILE)