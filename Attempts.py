
import os

def menu_output():
    print("""
    1. Открыть файл
    2. Сохранить файл
    3. Показать все контакты
    4. Создать контакт
    5. Найти контакт
    6. Изменить контакт
    7. Удалить контакт
    8. Выход""")




point = 1
note = ""

while point != 8:
    try:                                                        #Конструкция try-except введена для проверки на введение float значений
        os.system('cls')
        menu_output()
        point = int(input(f"{note}Укажите пункт меню: "))
        note = ""
        if point < 0 or point > 8:                              #fdgdfga
            os.system('cls')
            note = "(Указан несуществующий пункт меню) "
            #break
        elif point == 8:
            os.system('cls')
            print("Всего хорошего")
        else:
            print("Всё норм")
    except ValueError:
        note = "(Введите пункт меню) "
    # if point == 8:
    #     print("Всего хорошего")





#os.system('clear')

#    while point != 8:

