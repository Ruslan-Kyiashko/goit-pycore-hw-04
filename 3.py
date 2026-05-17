import sys
from pathlib import Path
from colorama import init, Fore

init(autoreset=True)

def print_all_files(directory_path, indent="    "):
    path = Path(directory_path)
    
    for item in path.iterdir():
        if item.is_file():
            # Файли виводимо без слеша
            print(Fore.GREEN + f"{indent}{item.name}")
        elif item.is_dir():
            # Папки виводимо синім кольором і додаємо слеш "/" в кінці
            print(Fore.BLUE + f"{indent}{item.name}/")
            # Рекурсивний виклик для підпапки з додатковими 4 пробілами відступу
            print_all_files(item, indent + "    ")

# Отримання шляху через аргумент командного рядка
if len(sys.argv) < 2:
    print("Помилка: Не вказано шлях до директорії.")
    sys.exit(1)

target_directory = Path(sys.argv[1])

# Перевірка помилок (чи існує папка)
if not target_directory.exists() or not target_directory.is_dir():
    print(f"Помилка: Шлях не існує або не є директорією.")
else:
    # Виводимо головну папу синім кольором зі слешем
    print(Fore.BLUE + f"{target_directory.name}/")
    # Запускаємо рекурсивний обхід для вмісту
    print_all_files(target_directory)

    #Приклад для введення в терміналі: python 3.py oldPythonCoreI3