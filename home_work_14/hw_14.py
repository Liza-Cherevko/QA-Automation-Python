from pathlib import Path
import csv
import json
import logging
import xml.etree.ElementTree as ET

# task1
folder = Path("home_work_14/csv")
# print(folder.exists())

# 1. Находим CSV-файлы
csv_file = folder.glob("*.csv")

# 2. Читаем оба файла
all_csv_data = []
for file in csv_file:
    with open(file, "r", encoding="utf-8") as file:
        reader = csv.reader(file)
        data = list(reader)
        all_csv_data.append(data)
    # print(data)

# 3. Объединяем данные в один лист
common_file_list = []
for lists in all_csv_data:
    for row in lists:
        common_file_list.append(row)
        # print(row)

# 4.удаление дубликатов
unique_rows = []
seen = set()
for row in common_file_list:
    row_tuple = tuple(row)
    if row_tuple not in seen:
        seen.add(row_tuple)
        unique_rows.append(row)

# 5. Создать файл с новым списком
result_path = Path("home_work_14/csv/result_cherevko.csv")
with open(result_path, "w", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(unique_rows)

# print("Готово! Дубликаты удалены.")


# task2

# 1. Находим папку с JSON
json_folder = Path("home_work_14/json_folder")

# 2. Находим все JSON-файлы
json_files = list(json_folder.glob("*.json"))

# 3. Создаём список для невалидных файлов
invalid_files = []

# 4. Проверяем каждый файл
for file in json_files:
    try:
        with open(file, "r", encoding="utf-8") as f:
            data = json.load(f)

    except json.JSONDecodeError as error:
        invalid_files.append(f"Файл: {file.name}\nОшибка: {error}\n")

# 5. Создаём файл для результатов
result_invalid_file = Path("home_work_14/invalid_json.txt")

# 6. Записываем результаты
with open(result_invalid_file, "w", encoding="utf-8") as f:
    f.writelines(invalid_files)

print(f"Проверено файлов: {len(json_files)}")
print(f"Невалидных файлов: {len(invalid_files)}")
print("Проверка завершена!")


# Настраиваем логирование
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

# Путь к XML-файлу
xml_file = Path("home_work_14/xml/groups.xml")


def find_group_data(group_value, number_value):

    # Читаем XML
    tree = ET.parse(xml_file)
    root = tree.getroot()

    # Ищем нужную группу
    for group in root.findall(".//group"):

        group_name = group.get("group") or group.findtext("group")
        number = group.get("number") or group.findtext("number")

        if group_name == str(group_value) and number == str(number_value):

            timing_exbytes = group.findtext("timingExbytes")
            incoming = group.findtext("incoming")

            logging.info(
                f"Group: {group_value}, Number: {number_value}, "
                f"timingExbytes: {timing_exbytes}, incoming: {incoming}"
            )

            return timing_exbytes, incoming

    logging.info(f"Group: {group_value}, Number: {number_value} не найдены")

    return None


# Вызов функции
find_group_data("Equity", 0)
