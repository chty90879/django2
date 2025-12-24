# Тема dict (словари) dictionary, изменяемые типы данных

# Словарь хранить пары ключ-значение

# Практика   (


# 1 popitem удаляем последний элемент

# dict = {
#     "name":"itachi",
#     "age":20,
# }
# dict.popitem()
# print(dict)
# kays ключи
# value значение


# # 2 update # добавляет новый элемент

# dict = {
#     "name":"sasuke",
#     "age":20,
#     "clan":"itachi",
# }
# dict.update({"power":"genjutsu"})
# print(dict)

# kays ключи
# value значение



# 3 pop удаление с именем 

# dict = {
#     "name":"sasuke",
#     "age":20,
#     "clan":"itachi",
# }
# dict.pop("name")
# print(dict)


# 4 изменение 

# dict = {
#     "name":"sasuke",
#     "age":20,
#     "clan":"itachi",
# }
# dict["name"] = "itachi"
# print(dict)


# 5 get получать значение с помошоью ключа

# dict = {
#     "name":"sasuke",
#     "age":20,
#     "clan":"itachi",
# }
# a = dict.get("name")
# print(a)


# 6  keys получает все ключи кроме значений 

# dict = {
#     "name":"sasuke",
#     "age":20,
#     "clan":"itachi",
# }
# a = dict.kays()
# print(a)



# 7 values получает все значения кроме ключей

# dict = {
#     "name":"sasuke",
#     "age":20,
#     "clan":"itachi",
# }
# a = dict.values()
# print(a)


# __________________________________________________________________________________________
# facebook = {
#     "first_name": "nazar",
#     "Surname": "sabyrbekov",
#     "number": 670009688,
#     "email": "sabyrbekovnazar@gmail.com",
#     "password": "N110218r",
#     "try password": "N110218r"
# }

# print("start:")
# print(facebook)

# # 1. Изменить пароль
# facebook["N110218r"] = "N110218azar"
# facebook["N110218r"]

# # 2. Добавить поле "region": "chui"
# facebook["bishek"] = "chui"

# # 3. Удалить поле "number"
# facebook["number"]

# # 4. Вывести все ключи и значения
# print("все ключи и значения:")


# # 5. Очистить словарь
# facebook.clear()

# print("конец словаря")
# print(facebook)


# ___________________________________________________________________

# fruits = { "apple": 3, "banana": 5, "orange": 2 }

# # Добавление элемента
# fruits["grape"] = 10
# print("После добавления grape:", fruits)

# # Удаление элемента через pop
# removed = fruits.pop("banana")
# print("Удалено 'banana':", removed, "Словарь после удаления:", fruits)

# # Обновление значения с помощью update
# fruits.update({"orange": 4})
# print("После обновления orange:", fruits)

# # Получение длины словаря
# print("Длина словаря:", len(fruits))

# # Очистка словаря
# fruits.clear()
# print("Словарь после очистки:", fruits)

# # Безопасное получение значения через get
# value = fruits.get("pear", "Ключ не найден")
# print("Результат get для 'pear':", value)

total = 0
while True:
    num = int(input("Введите число (0 для выхода): "))
    if num == 0:
        break
    total += num
print("Сумма введенных чисел:", total)

for i in range(1, 21):
    if i % 2 == 0:
        print(i, end=' ')
print()  # Для перевода строки после вывода

for i in range(2, 21, 2):
    print(i, end=' ')
print()