
import os
import json
file_status = []

def menu_output():
    if file_status == []:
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
    while check == 0:                  #while нужен для того, чтобы не крашить программу, при указании неверного файла
        os.system('cls')
        menu_output()
        title = input("Введите название файла: ")
        if title == "contacts.json":
            check = 1
            with open(title, "r", encoding='utf-8') as file:
                data = json.load(file)
                print("Файл успешно открыт, контактов в списке: ", len(data))
                return data
                # for i in data:
                #     print(i["id"], ") ", i["name"], " - ", i["phone"], "; ", i ["comment"])
        else:
            print("Неверное имя файла")


def file_save(new_data):
    with open('contacts.json', 'w', encoding='utf-8') as file:
        json.dump(new_data, file, ensure_ascii=False, indent=4)


point = 1
note = ""

while point != 8:
    try:                                                        #Конструкция try-except введена для проверки на введение float значений
        os.system('cls')
        menu_output()
        point = int(input(f"{note}Укажите пункт меню: "))
        note = ""
        if point < 0 or point > 8:
            os.system('cls')
            note = "!Указан несуществующий пункт меню\n"
            #break
        elif point == 8:
            os.system('cls')
            print("Всего хорошего")
        elif point == 1:
            file_status = file_open() #file_status - переменная, которая хранит в себе словарь из файла json
            note = f"Файл успешно открыт, контактов в списке: {len(file_status)}\n"
        elif file_status == []:
            note = "!Сначала необходимо открыть файл\n"
        elif point == 2:
            file_save(file_status)
            note = "!Файл сохранён\n"


    except ValueError:
        note = "(Введено некорректное значение) "
