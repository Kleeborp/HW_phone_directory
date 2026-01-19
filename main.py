import os
import json

content = []


def menu_output():
    if content == []:
        print("1. Открыть файл")
    else:
        print("1. Открыть файл (v)")
    print("""2. Сохранить файл
3. Показать все контакты
4. Создать контакт
5. Найти контакт
6. Изменить контакт
7. Удалить контакт
8. Выход""")


def file_open():
    check = 0
    while check == 0:  # while нужен для того, чтобы не крашить программу, при указании неверного файла
        os.system('cls')
        menu_output()
        title = input("Введите название файла: ")
        if title == "contacts.json":
            check = 1
            with open(title, "r", encoding='utf-8') as file:
                data = json.load(file)
                print("Файл успешно открыт, контактов в списке: ", len(data))
                return title, data

        else:
            print("Неверное имя файла")


def file_save(file_title, new_data):
    with open(file_title, 'w', encoding='utf-8') as file:
        json.dump(new_data, file, ensure_ascii=False, indent=4)


def show_all_contacts(file_title):
    with open(file_title, 'r', encoding='utf-8') as file:
        data = json.load(file)
        for i in data:
            print(i["id"], ") ", i["name"], " - ", i["phone"], "; ", i["comment"])


def add_contact(file_title, content):
    os.system('cls')
    menu_output()
    name_contact = input("Введите имя контакта: ")

    i = 0
    while i == 0:
        try:
            number_contact = int(input("\nВведите номер контакта: "))
            i = 1
        except ValueError:
            print("!Введён некореектный формат номера")

    comment_contact = input("\nВведите комментарий: ")

    new_contact = {"id": int(len(content)) + 1, "name": name_contact, "phone": number_contact, "comment": comment_contact}

    with open(file_title, 'r', encoding='utf-8') as file:
        data = json.load(file)

    data.append(new_contact)

    with open(file_title, 'w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False, indent=4)
        return file_title, data


point = 1
note = ""

while point != 8:
    try:  # Конструкция try-except введена для проверки на введение float значений
        os.system('cls')
        menu_output()
        point = int(input(f"{note}Укажите пункт меню: "))
        note = ""
        if point < 0 or point > 8:
            os.system('cls')
            note = "!Указан несуществующий пункт меню\n"
            # break
        elif point == 8:
            os.system('cls')
            print("Всего хорошего")
        elif point == 1:
            file_name, content = file_open()  # file_name, content - переменные, которые хранят в себе название файла и словарь из файла json
            note = f"Файл успешно открыт, контактов в списке: {len(content)}\n"
        elif content == []:
            note = "!Сначала необходимо открыть файл\n"
        elif point == 2:
            file_save(file_name, content)
            note = "!Файл сохранён\n"
        elif point == 3:
            show_all_contacts(file_name)
            input("\nДля возврата в меню, нажните Enter")
        elif point == 4:
            file_name, content = add_contact(file_name, content)
            note = "Контакт успешно добавлен\n"



    except ValueError:
        note = "(Введено некорректное значение) "
