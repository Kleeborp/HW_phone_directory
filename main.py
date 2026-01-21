import os
import json


content = []
data_len = 0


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


def check_id(data):
    k = 0
    while k == 0:
        try:
            user_request_id = int(input("Введите ID контакта, который хотите изменить: "))
            for i in data:
                if user_request_id == i["id"]:
                    k = 1
                    return user_request_id
            print("Запрошенный ID не найден") if k == 0 else print("")
        except ValueError:
            print("!Введён некорректный формат ID")

def file_open():
    check = 0
    note = ""
    while check == 0:  # while нужен для того, чтобы не крашить программу, при указании неверного файла
        os.system('cls')
        menu_output()
        title = input(f"{note}Введите название файла: ")
        if title == "contacts.json":
            check = 1
            with open(title, "r", encoding='utf-8') as file:
                data = json.load(file)
                print("Файл успешно открыт, контактов в списке: ", len(data))
                return title, data, len(data)

        else:
            note = "Неверное имя файла!\n"


def file_save(file_title, new_data):
    with open(file_title, 'w', encoding='utf-8') as file:
        json.dump(new_data, file, ensure_ascii=False, indent=4)


def show_all_contacts(data):
    os.system('cls')
    for i in data:
        print(i["id"], ") ", i["name"], " - ", i["phone"], "; ", i["comment"])


def add_contact(file_title, data_len):
    os.system('cls')
    menu_output()
    name_contact = input("Введите имя контакта: ")

    i = 0
    while i == 0:
        try:
            number_contact = int(input("\nВведите номер контакта: "))
            i = 1
        except ValueError:
            print("!Введён некорректный формат номера")

    comment_contact = input("\nВведите комментарий: ")

    new_contact = {"id": int(data_len) + 1, "name": name_contact, "phone": number_contact, "comment": comment_contact}
    data_len += 1

    with open(file_title, 'r', encoding='utf-8') as file:
        data = json.load(file)

    data.append(new_contact)

    return data, data_len


def find_contact(data):
    os.system('cls')
    menu_output()
    result = []

    counter = 0
    user_request = input("Введите ФИО, номер телефона или ключевое слово: ")
    for i in data:
        if user_request.lower() in str(i).lower():
            result.append(i)
            counter += 1

    if counter == 0:
        os.system('cls')
        print("Ничего не найдено")
    else:
        os.system('cls')
        for i in result:
            print(i["id"], ") ", i["name"], " - ", i["phone"], "; ", i["comment"])

def edit_contact(data):
    os.system('cls')
    menu_output()

    id_numb = check_id(data)

    user_request_name = input("Введите новое имя или нажмите Enter, чтобы пропустить: ")

    i = 0
    while i == 0:
        user_request_numb = input("Введите новый номер или нажмите Enter, чтобы пропустить: ")
        if user_request_numb == "":
            break
        else:
            try:
                int(user_request_numb)
                i = 1
            except ValueError:
                print("!Введён некорректный формат номера")

    user_request_comment = input("Введите новый комментарий или нажмите Enter, чтобы пропустить: ")

    for i in data:
        if id_numb == (i["id"]):
            i["name"] = user_request_name if user_request_name != "" else i["name"]
            i["phone"] = user_request_numb if user_request_numb != "" else i["phone"]
            i["comment"] = user_request_comment if user_request_comment != "" else i["comment"]
            break

    return data

def del_contact(data):
    os.system('cls')
    menu_output()

    id_numb = check_id(data)

    for i in data:
        if id_numb == (i["id"]):
            data.remove(i)
            return data

point = 1
note = ""

check_changes = 0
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
            while True:
                os.system('cls')
                if check_changes == 0:
                    os.system('cls')
                    print("Всего хорошего")
                    break
                user_answer = input("Сохранить изменения? (y/n): ")
                if user_answer.lower() == "y":
                    file_save(file_name, content)
                    os.system('cls')
                    print("Файл сохранён!")
                    print("Всего хорошего")
                    break
                elif user_answer.lower() == "n":
                    os.system('cls')
                    print("Всего хорошего")
                    break

        elif point == 1:
            file_name, content, data_len = file_open()  # file_name, content - переменные, которые хранят в себе название файла и словарь из файла json
            note = f"Файл успешно открыт, контактов в списке: {len(content)}\n"
        elif content == []:
            note = "!Сначала необходимо открыть файл\n"
        elif point == 2:
            file_save(file_name, content)
            note = "!Файл сохранён\n"
        elif point == 3:
            show_all_contacts(content)
            input("\nДля возврата в меню, нажните Enter")
        elif point == 4:
            content, data_len = add_contact(file_name, data_len)
            note = "Контакт успешно добавлен\n"
            check_changes = 1
        elif point == 5:
            find_contact(content)
            input("\nДля возврата в меню, нажните Enter")
        elif point == 6:
            content = edit_contact(content)
            note = "Контакт успешно изменён\n"
            check_changes = 1
        else:
            content = del_contact(content)
            note = "Контакт удалён\n"
            check_changes = 1

    except ValueError:
        note = "(Введено некорректное значение) "
