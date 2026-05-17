def get_cats_info(path):
    cats=[]
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                line_to_list = line.strip().split(',')  #Прибираємо символи в кінці рядка і перетворюємо рядок на список
                cats.append({"id":line_to_list[0],"name":line_to_list[1],"age":line_to_list[2]})
        pass
        return cats
    except FileNotFoundError:
        print(f"Помилка: файл не знайдено!")
        return []
cats_info = get_cats_info("C:/Projects/goit-pycore-hw-04/cats.txt")
print(cats_info)

