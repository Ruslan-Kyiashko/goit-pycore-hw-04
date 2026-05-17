import re

def total_salary(path):
    total = 0
    developer_count = 0
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                line_to_list = re.split(r',',line)
                salary = int(line_to_list[1])
                total += salary
                developer_count += 1
        pass
        average = total / developer_count
        return (total, average)
    except FileNotFoundError:
        print(f"Помилка: файл не знайдено!")
        return (None, None)
total, average = total_salary("C:/Projects/goit-pycore-hw-04/salary.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")