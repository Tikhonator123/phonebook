# Создание пустой телефонной книги
phonebook = {}

# Заполнение телефонной книги (введем 3 записи через консоль)
for i in range(3):
    name = input("Введите имя друга: ")
    number = input("Введите номер телефона: ")
    phonebook[name] = number

print("\nСписок имён (ключи):")
print(phonebook.keys())

print("\nСписок телефонов (значения):")
print(phonebook.values())

print("\nТелефонная книга (записи):")
for name, number in phonebook.items():
    print(f"Контакт: {name} Телефон: {number}")

# Добавление двух новых друзей
for i in range(2):
    name = input("\nВведите имя нового друга: ")
    number = input("Введите номер телефона: ")
    phonebook[name] = number

# Изменение номера телефона
friend_to_edit = input("\nВведите имя друга, чей номер хотите изменить: ")
if friend_to_edit in phonebook:
    new_number = input("Введите новый номер телефона: ")
    phonebook[friend_to_edit] = new_number
else:
    print("Такого друга нет в телефонной книге.")

# Удаление или добавление записи
friend = input("\nВведите имя друга для удаления или добавления: ")
if friend in phonebook:
    del phonebook[friend]
    print(f"{friend} удалён из телефонной книги.")
else:
    number = input("Введите номер телефона для нового контакта: ")
    phonebook[friend] = number
    print(f"{friend} добавлен в телефонную книгу.")

# Итоговый вывод
print("\nОбновлённая телефонная книга:")
for name, number in phonebook.items():
    print(f"Контакт: {name} Телефон: {number}")
