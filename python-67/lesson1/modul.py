# Введение в модули Python: random


# Библиотека random предоставляет функции для генерации случайных чисел.

# 1 практика случайными числами в движении от 
# import random
# import random
# print((random.randint(1,10)))  
       
# Генерирует случайное целое число от 1 до 10



# 2 практика случайными числами в плаваюшей точкой
# import random
# print(random.uniform(1, 10))

# 3 случый выбор из списка используя random.choice
# import random
# a = ["apple", "banana", "cherry"]
# print(random.choice(a))  # Выбирает случайный элемент из списка a   

# import pyfiglet

# text = "nazar"
# print(pyfiglet.figlet_format(text, font="slant"))  # Выводит текст в стиле ASCII-арт с использованием шрифта "slant"

# import pyfiglet

# fonts = pyfiglet(2)

# fonts.sort(2)

# fifth_font = fonts[4]

# figlet = pyfiglet.Figlet(font=fifth_font)

# print(f"Пятый шрифт: {fifth_font}")

# print(figlet.renderText("Пример"))

# классные работа 

# 1  Компьютер загадывает число от 1 до 10, а пользователь пытается его угадать.



# 2  используя pyfiglet показать 5 шрифт 9 : 35     5 мин перерыв 9:40

import random
import string

# Запрашиваем у пользователя длину пароля
length = int(input("8: "))

# Символы, которые могут входить в пароль
characters = string.ascii_letters + string.digits  # латинские буквы + цифры

# Генерация пароля
password = ''.join(random.choice(characters) for _ in range(length))

# Вывод результата
print("N110218r:", password)
