# # Класс и обьект 

# # Класс — это шаблон (структура) для создания объектов.
# # Объекты — это конкретные экземпляры класса, которые имеют свойства (атрибуты) и действия (методы).


#   # 1.  Объединение данных и логики: Свойства и методы объединяются в одном блоке.
#   # 2.  Переиспользование кода: Можно создавать много объектов одного класса.
#   # 3.  Упрощение работы: Код становится структурированным и понятным.
#   # 4.  ООП: Классы — основа объектно-ориентированного программирования (ООП).

# 1 практика

# class Car:

#     def __init__(self, year, speed, price, name):  # Метод инициализации (конструктор)
#         self.year = year    # Атрибут класса
#         self.speed = speed
#         self.price = price
#         self.name = name

#     def info(self):
#         return f"название машины {self.name} модель,{self.year} года, {self.speed} км/ч, {self.price} сом"

# object = Car("Toyota", 2020, 240, 20000, "Toyota Camry")
# object.info()












# class work 

# создать класс c названием Tank
# добавить 4 5 атрибутов
# добавить 1 метод
# вызваете класс и метод


# class work

# class Tank:
#     def __init__(self, name, model, armor, firepower, speed):  
#         self.name = name
#         self.model = model
#         self.armor = armor
#         self.firepower = firepower
#         self.speed = speed

#     def info(self):
#         print(f"Танк {self.name} модель {self.model}, броня: {self.armor}, огневая мощь: {self.firepower}, скорость: {self.speed} км/ч")

# object = Tank("T-34", "МС", 45, 76, "90 км/ч")
# object.info()








class Book:
    def init(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        self.is_borrowed = False

    def borrow(self):
        if not self.is_borrowed:
            self.is_borrowed = True
            print(f'Книга "{self.title}" теперь взята.')
        else:
            print(f'Книга "{self.title}" уже занята.')

    def return_book(self):
        if self.is_borrowed:
            self.is_borrowed = False
            print(f'Книга "{self.title}" возвращена в библиотеку.')
        else:
            print(f'Книга "{self.title}" уже находится в библиотеке.')

    def info(self):
        status = "Взята" if self.is_borrowed else "Доступна"
        print(f'Название: {self.title}\nАвтор: {self.author}\nГод издания: {self.year}\nСтатус: {status}')
book = Book()
book.init("sinister", "Джон Стивенс", 2023) 
book.info()