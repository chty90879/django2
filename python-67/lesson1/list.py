# Тема list - список изменяемый данные
# []

# пример
# group67 = ["nazar","ismail","alymber"]
# print(group67)

# str = ["nazar","ismail","alymber"]
# print(str)


# 1 append добавдяем элемент
# group67 = ["nazar","ismail","alymber"]
# group67.append("umar")
# print(group67)


# 2 insert добавляем элемент по индексу
# group67 = ["nazar","ismail","alymber"]
# group67.insert(0,"umar")
# print(group67)

# 3 remove удалить элемент по имени
# group67 = ["nazar","ismail","alymber"]
# group67.remove("ismail")
# print(group67)

# 4 clear удаляет список
# group67 = ["nazar","ismail","alymber"]
# group67.clear()
# print(group67)

# # 5 pop удаляет элемент по индексу
# group67 = ["nazar","ismail","alymber"]
# group67.pop(2)
# print(group67)

# # 6 len санап берет канча элемент турат
# group67 = ["nazar","ismail","alymber"]
# print(len(group67))



# --------------------------------------------------------------
# 1. Тизмениң ичиндеги эң чоң санын чыгаргыла.
# list = [12, 34, 56, 78, 90]
# print(max(list))

# # 2. Тизмениң ичиндеги эң кичинекей санын чыгаргыла.
# list = [12, 34, 56, 78, 90]
# print(min(list))

# # 3. Тизмениң элементтерин ирээттеңиз.
# list = [7, 6, 5, 4, 3, 2, 1, 0]
# print(sorted(list))

# # 4. Тизмеде канча элемент бар аныктаңыз.
# list = ['python', 'php', 'java', 'goolang']
# print(len(list))

# # 5. Тизмеге html деген элементти кошуу.
# list = ['python', 'php', 'java', 'goolang']
# list.append('html')
# print(list)






# _________________________________________________________________

# Исходный список
lst = [1, 2, 3, 4, 5, 6, 7]

# 1. Добавляем число 8 с помощью append и выводим список
lst.append(8)
print("Добавления 8:", lst)

# 2. Удаляем число 5 с помощью pop и выводим список
index_of_5 = lst.index(5)  # Находим индекс числа 5
lst.pop(index_of_5)
print("Удаления 5:", lst)

# 3. Добавляем цифру 3 через insert на индекс 2 и выводим список
lst.insert(2, 3)
print("Вставки 3 на индекс 2:", lst)

# 4. Получаем длину списка через len и показываем
length = len(lst)
print("Длина списка:", length)

# 5. Очищаем список с помощью clear и показываем
lst.clear()
print("Очистки:", lst)
