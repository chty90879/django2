# Turtle — это встроенная библиотека Python для создания простой графики.
# Она позволяет рисовать линии, фигуры и даже сложные изображения. 
# Работа с turtle основана на управлении “черепашкой”, которая движется по экрану
# оставляя след.

# from turtle import *
# color('red', 'yellow')  
# begin_fill()  
# while True:
#     forward(200)  
#     left(170)  
#     if abs(pos()) < 1:
#         break
# end_fill()
# done()  


from turtle import *
import time

def draw_vertical_line(x, y, length, color, width=20):
    penup()
    goto(x, y)
    pendown()
    pencolor(color)
    pensize(width)
    setheading(90)  # вверх
    forward(length)

def draw_diagonal_line(x, y, length, angle, color, width=20):
    penup()
    goto(x, y)
    pendown()
    pencolor(color)
    pensize(width)
    setheading(angle)
    forward(length)

def draw_netflix_logo():
    bgcolor("black")  # Черный фон как у Netflix
    speed(0)
    hideturtle()

# Цвета градиента (от темно-красного к ярко-красному)
colors = ["#E50914", "#F02828", "#F6303F", "#FF4D4D"]

# Рисуем "N" с градиентом
for i, col in enumerate(colors):
    offset = i * 10
    draw_vertical_line(-50 + offset, -150, 300, col)
    draw_diagonal_line(-50 + offset, -150, 350, 60, col)
    draw_vertical_line(120 + offset, -150, 300, col)

# Текст "NETFLIX"
penup()
goto(-100, -200)
color("white")  # теперь не конфликтует
write("NETFLIX", font=("Arial", 40, "bold"))

draw_netflix_logo()
done()