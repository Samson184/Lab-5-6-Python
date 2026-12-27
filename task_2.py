import csv

INPUT_FILE = "inflation_ukraine.csv"

# Зчитування даних із CSV-файлу
def read_csv_data(filename):
    rows = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    value = float(row["Inflation (%)"])
                    rows.append({
                        "Country": row["Country"],
                        "Year": row["Year"],
                        "Inflation (%)": value
                    })
                except (ValueError, KeyError):
                    continue
        return rows
    except FileNotFoundError:
        print(f"Файл {filename} не знайдено!")
        return None
    except OSError as e:
        print("Помилка відкриття файлу:", e)
        return None


# Пошук найнижчого та найвищого значень показника
def find_min_max(rows):
    min_row = rows[0]
    max_row = rows[0]
    for row in rows[1:]:
        if row["Inflation (%)"] < min_row["Inflation (%)"]:
            min_row = row
        if row["Inflation (%)"] > max_row["Inflation (%)"]:
            max_row = row
    return min_row, max_row


# Збереження результатів у новий CSV-файл із заголовками
def save_results(filename, min_row, max_row):
    try:
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Type", "Country", "Year", "Inflation (%)"])
            writer.writerow(["Min", min_row["Country"], min_row["Year"], min_row["Inflation (%)"]])
            writer.writerow(["Max", max_row["Country"], max_row["Year"], max_row["Inflation (%)"]])
        print(f"Результати збережено у файл {filename}")
        return True
    except OSError as e:
        print("Помилка запису файлу:", e)
        return False


# Введення та перевірка назви вихідного файлу
def get_output_filename():
    invalid_chars = '<>:"/\\|?*'
    while True:
        name = input("Введіть назву нового CSV-файлу: ").strip()
        if not name:
            print("Помилка: назва файлу не може бути порожньою.")
            continue
        if any(ch in name for ch in invalid_chars):
            print("Помилка: назва файлу містить недопустимі символи.")
            continue
        if not name.lower().endswith(".csv"):
            name += ".csv"
        if name.lower() == INPUT_FILE.lower():
            print("Помилка: вкажіть іншу назву, щоб не перезаписати вхідний файл.")
            continue
        return name


# Основний запуск програми
rows = read_csv_data(INPUT_FILE)
if rows:
    print("Дані з файлу:")
    for row in rows:
        print(f"{row['Country']} ({row['Year']}): {row['Inflation (%)']}%")

    min_row, max_row = find_min_max(rows)
    print("\nРезультати пошуку:")
    print(f"Найнижча інфляція: {min_row['Year']} — {min_row['Inflation (%)']}%")
    print(f"Найвища інфляція: {max_row['Year']} — {max_row['Inflation (%)']}%")

    output_file = get_output_filename()
    if save_results(output_file, min_row, max_row):
        try:
            with open(output_file, "r", encoding="utf-8") as file:
                print(f"\nЗміст файлу {output_file}:")
                print(file.read().strip())
        except OSError as e:
            print("Помилка читання вихідного файлу:", e)
elif rows is not None:
    print("У файлі немає коректних даних для обробки.")