# повторение Python

# типы данных

# int = 12

# str = "Hello, World!", "Одинарный", """диалог"""

# list = ["python",2025,True]
# list.remove(2025)
# print(list)

# bool = True == 1 , False == 0


# dict = { 
#     "name": "UMAR" #словарь
# }

# dict.update({"age": 14})
# print(dict)

# number = 10
# numberTwo = 20
# print(f"Сумма {number} и {numberTwo} равна {number + numberTwo}")
# Функция для сложения двух чисел

# цикл в python
# for while 
# for i in range(1, 11):
#     print(i)



# 1 Создаем данную строку
s = 'исмаил сидел на трубе и думал о жизни 8'
print(f"1. Исходная строка: '{s}'")

# 2 Получаем ее длину
length = len(s)
print(f"2. Длина строки: {length}")

# 3 Операция сложения со строкой '.'
s_plus = s + '.'
print(f"3. Строка с добавлением '.': '{s_plus}'")

# 4 Проверяем, входит ли подстрока '8' в заданную строку
sub_in = '8' in s
print(f"4. Подстрока '8' в строке: {'да' if sub_in else 'нет'}")

# 5 Считаем количество вхождений подстроки 'ре'
count_sub = s.count('')
print(f"5. Количество вхождений '': {count_sub}")

# 6 Получаем предпоследний символ строки
prelast_char = s[-2]
print(f"6. Предпоследний символ: '{prelast_char}'")

# 7 Получаем все символы с нечетными индексами
odd_chars = s[1::2]
print(f"7. Символы с нечетными индексами: '{odd_chars}'")

# 8 Определяем, сколько слов в строке
word_count = len(s.split())
print(f"8. Количество слов в строке: {word_count}")

# 9 Переворачиваем строку
reversed_s = s[::-1]
print(f"9. Перевернутая строка: '{reversed_s}'")

# 10 Изменяем строку в нижнем регистре на верхний
upper_s = s.upper()
print(f"10. Строка в верхнем регистре: '{upper_s}'")