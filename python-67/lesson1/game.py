# Pygame — это библиотека Python для разработки игр и мультимедийных приложений.
# Она предоставляет инструменты для работы с графикой, звуком,
# обработкой событий и многого другого.



# Что можно сделать с помощью Pygame?
#   1.  Создание игр: Простых 2D-игр, например, платформеров, головоломок или стрелялок.
#   2.  Работа с графикой: Отрисовка изображений, создание анимации.
#   3.  Звук и музыка: Воспроизведение звуковых эффектов и музыки.
#   4.  Обработка событий: Реакция на действия пользователя, такие как нажатие клавиш или движения мыши.

#1 игра угадай цвет 

# import pygame #библиотека для создания игр
# import random # библиотека для генерации случайных чисел
# import sys  # библиотека для работы с системными функциями

# #2 Инициализация Pygame
# pygame.init()

# #3 cоздание окна 
# width, height = 800, 600  # Ширина и высота окна
# screen = pygame.display.set_mode((width, height))  # Создание окна
# pygame.display.set_caption("Угадай цвет")  # Заголовок окна

# #4 Определение цветов
# COLORS = {
#     "RED": (255, 0, 0),
#     "GREEN": (0, 255, 0),
#     "BLUE": (0, 0, 255),
#     "YELLOW": (255, 255, 0),
#     "PURPLE": (128, 0, 128),
#     "ORANGE": (255, 165, 0),
#     "CYAN": (0, 255, 255),
#     "MAGENTA": (255, 0, 255),
#     "BLACK": (0, 0, 0),
#     "WHITE": (255, 255, 255)
# }

# # Список цветов и текущий цвет
# color_keys = list(COLORS.keys())
# current_color = random.choice(color_keys)  # Случайный начальный цвет

# # Основной игровой цикл
# while True: # бесконечный цикл
#     for event in pygame.event.get(): # Обработка событий
#         if event.type == pygame.QUIT:  # Закрытие окна
#             pygame.quit()  # Выход из Pygame
#             sys.exit()  # Выход из программы

# if event.type == pygame.KEYDOWN:  # Проверка нажатия клавиши
#             # Изменение цвета фона при нажатии любой клавиши
#             if event.key == pygame.K_r:  # Если нажата 'R'
#                 current_color = "RED"
#             elif event.key == pygame.K_g:  # Если нажата 'G'
#                 current_color = "GREEN"
#             elif event.key == pygame.K_b:  # Если нажата 'B'
#                 current_color = "BLUE"
#             elif event.key == pygame.K_y:  # Если нажата 'Y'
#                 current_color = "YELLOW"
#             elif event.key == pygame.K_c:  # Если нажата 'C'
#                current_color = "CYAN"
#              elif event.key == pygame.K_m:  # Если нажата 'M'
#                  current_color = "MAGENTA"
#              elif event.key == pygame.K_w:  # Если нажата 'W'
#                  current_color = "WHITE"
#              elif event.key == pygame.K_k:  # Если нажата 'K'
#                  current_color = "BLACK"
#             elif event.key == pygame.K_z:
#                  current_color = "TEAL" 
#              elif event.key == pygame.K_p: 
# #                 current_color = "PURPLE"  
# #             elif event.key == pygame.K_g:  #
# #                 current_color = "GREY"
# #             elif event.key == pygame.K_l:
# #                 current_color = "PINK" 
# #             elif event.key == pygame.K_o: 
# #                 current_color = "VIOLET"
                
                
# #     # Заливка экрана текущим цветом
# #     screen.fill(COLORS[current_color])

#     # Обновление экрана
#     pygame.display.flip()
# #     # Ограничение FPS 
# #     # pygame.time.Clock().tick(60)  # 60 кадров в секунду




# # Импортируем pygame, sys и random для работы с Pygame, системными функциями и генерацией случайных чисел
# import pygame
# import sys
# import random

# # Инициализация Pygame и аудио
# pygame.init()
# pygame.mixer.init()

# # Установка размеров окна
# window_size = (800, 600)
# screen = pygame.display.set_mode(window_size)
# pygame.display.set_caption("Угадай цвет!")

# # Цвета и соответствующие аудиофайлы из папки "music"
# COLORS = {
#     "RED": ((255, 0, 0), "music/red.mp3"),
#     "GREEN": ((0, 255, 0), "music/green.mp3"),
#     "BLUE": ((0, 0, 255), "music/blue.mp3"),
#     "YELLOW": ((255, 255, 0), "music/yellow.mp3"),
#     "CYAN": ((0, 255, 255), "music/cyan.mp3"),
#     "MAGENTA": ((255, 0, 255), "music/magenta.mp3"),
#     "WHITE": ((255, 255, 255), "music/white.mp3"),
#     "BLACK": ((0, 0, 0), "music/black.mp3"),
#     "TEAL": ((0, 128, 128), "music/teal.mp3"),
#     "PURPLE": ((128, 0, 128), "music/purple.mp3"),
#     "ORANGE": ((255, 165, 0), "music/orange.mp3"),
#     "INDIGO": ((75, 0, 130), "music/indigo.mp3"),
#     "VIOLET": ((238, 130, 238), "music/violet.mp3"),
#     "LIME": ((50, 205, 50), "music/lime.mp3"),
#     "TURQUOISE": ((64, 224, 208), "music/turquoise.mp3"),
# }

# # Выбор случайного цвета в начале
# current_color = random.choice(list(COLORS.keys()))

# # Функция смены музыки
# def play_music(color):
#     pygame.mixer.music.load(COLORS[color][1])  # Загружаем файл из папки "music"
#     pygame.mixer.music.play(-1)  # Запускаем музыку в цикле

# # Воспроизведение музыки для стартового цвета
# play_music(current_color)

# # Добавьте новые цвета в словарь COLORS:
# COLORS.update({
#     "GRAY": ((128, 128, 128), "music/gray.mp3"),
#     "BROWN": ((139, 69, 19), "music/brown.mp3"),
#     "SILVER": ((192, 192, 192), "music/silver.mp3"),
#     "GOLD": ((255, 215, 0), "music/gold.mp3"),
#     "PINK": ((255, 192, 203), "music/pink.mp3"),
#     "BEIGE": ((245, 245, 220), "music/beige.mp3"),
#     "OLIVE": ((128, 128, 0), "music/olive.mp3"),
#     "AQUA": ((0, 255, 255), "music/aqua.mp3"),
#     "MAROON": ((128, 0, 0), "music/maroon.mp3"),
#     "NAVY": ((0, 0, 128), "music/navy.mp3"),
#     "EMERALD": ((80, 200, 120), "music/emerald.mp3"),
#     "DARKGREEN": ((0, 100, 0), "music/darkgreen.mp3"),
#     "LIGHTBLUE": ((173, 216, 230), "music/lightblue.mp3"),
#     "DARKVIOLET": ((148, 0, 211), "music/darkviolet.mp3"),
#     "LIGHTYELLOW": ((255, 255, 224), "music/lightyellow.mp3"),
#     "DARKORANGE": ((255, 140, 0), "music/darkorange.mp3"),
# })

# # Основной игровой цикл
# while True:
#     for event in pygame.event.get():  # Обработка событий
#         if event.type == pygame.QUIT:  # Закрытие окна
#             pygame.quit()
#             sys.exit()

# if event.type == pygame.KEYDOWN:  # Проверка нажатия клавиши
#             if event.key == pygame.K_r: current_color = "RED"
#             elif event.key == pygame.K_g: current_color = "GREEN"
#             elif event.key == pygame.K_b: current_color = "BLUE"
#             elif event.key == pygame.K_y: current_color = "YELLOW"
#             elif event.key == pygame.K_c: current_color = "CYAN"
#             elif event.key == pygame.K_m: current_color = "MAGENTA"
#             elif event.key == pygame.K_w: current_color = "WHITE"
#             elif event.key == pygame.K_k: current_color = "BLACK"
#             elif event.key == pygame.K_t: current_color = "TEAL"
#             elif event.key == pygame.K_p: current_color = "PURPLE"
#             elif event.key == pygame.K_o: current_color = "ORANGE"
#             elif event.key == pygame.K_i: current_color = "INDIGO"
#             elif event.key == pygame.K_v: current_color = "VIOLET"
#             elif event.key == pygame.K_l: current_color = "LIME"
#             elif event.key == pygame.K_u: current_color = "TURQUOISE"
#             elif event.key == pygame.K_a: current_color = "GRAY"
#             elif event.key == pygame.K_d: current_color = "BROWN"
#             elif event.key == pygame.K_s: current_color = "SILVER"
#             elif event.key == pygame.K_f: current_color = "GOLD"
#             elif event.key == pygame.K_q: current_color = "PINK"
#             elif event.key == pygame.K_z: current_color = "BEIGE"
#             elif event.key == pygame.K_x: current_color = "OLIVE"
#             elif event.key == pygame.K_j: current_color = "AQUA"
#             elif event.key == pygame.K_h: current_color = "MAROON"
#             elif event.key == pygame.K_n: current_color = "NAVY"
#             elif event.key == pygame.K_e: current_color = "EMERALD"
#             elif event.key == pygame.K_1: current_color = "DARKGREEN"
#             elif event.key == pygame.K_2: current_color = "LIGHTBLUE"
#             elif event.key == pygame.K_3: current_color = "DARKVIOLET"
#             elif event.key == pygame.K_4: current_color = "LIGHTYELLOW"
#             elif event.key == pygame.K_5: current_color = "DARKORANGE"
#             elif event.key == pygame.K_ESCAPE:
#                 pygame.quit()
#                 sys.exit()

#             # Смена музыки при изменении цвета
#             play_music(current_color)

#     # Заливка экрана текущим цветом
# screen.fill(COLORS[current_color][0])

#     # Обновление экрана
# pygame.display.flip()

# как сменить цвет в игре "Угадай цвет!"?
# Чтобы сменить цвет в игре "Угадай цвет!", нажмите соответствующую клавишу:
# - R для красного (RED)
# - G для зеленого (GREEN)
# - B для синего (BLUE)
# - Y для желтого (YELLOW)
# - C для голубого (CYAN)
# - M для пурпурного (MAGENTA)
# - W для белого (WHITE)
# - K для черного (BLACK)
# - T для бирюзового (TEAL)
# - P для фиолетового (PURPLE)
# - O для оранжевого (ORANGE)
# - I для индиго (INDIGO)
# - V для фиолетового (VIOLET)
# - L для лаймового (LIME)
# - U для бирюзового (TURQUOISE)
# - ESC для выхода из игры
# - A для серого (GRAY)
# - D для коричневого (BROWN)
# - S для серебряного (SILVER)
# - F для золотого (GOLD)
# - Q для розового (PINK)
# - Z для бежевого (BEIGE)
# - X для оливкового (OLIVE)
# - J для морской волны (AQUA)
# - H для бордового (MAROON)
# - N для темно-синего (NAVY)
# - E для изумрудного (EMERALD)
# - 1 для темно-зеленого (DARKGREEN)
# - 2 для светло-голубого (LIGHTBLUE)
# - 3 для темно-фиолетового (DARKVIOLET)
# - 4 для светло-желтого (LIGHTYELLOW)
# - 5 для темно-оранжевого (DARKORANGE)

# Данная игра написана на языке Python.
# ПРИМЕЧАНИЕ: Музыка из данной игры есть на открытых источниках.sd





# import pygame, random

# pygame.init()
# W, H = 300, 600
# win = pygame.display.set_mode((W, H))
# clock = pygame.time.Clock()

# grid_size = 30
# cols, rows = W // grid_size, H // grid_size

# # Фигуры
# shapes = [
#     [[1, 1, 1, 1]],  # I
#     [[1, 1], [1, 1]],  # O
#     [[0, 1, 0], [1, 1, 1]],  # T
#     [[1, 0, 0], [1, 1, 1]],  # J
#     [[0, 0, 1], [1, 1, 1]],  # L
#     [[1, 1, 0], [0, 1, 1]],  # S
#     [[0, 1, 1], [1, 1, 0]],  # Z
# ]

# # Цвета
# colors = [(255,0,0),(0,255,0),(0,0,255),(255,255,0),(0,255,255),(255,0,255),(200,100,50)]

# def draw_matrix(matrix, offset):
#     off_x, off_y = offset
#     for y, row in enumerate(matrix):
#         for x, cell in enumerate(row):
#             if cell:
#                 pygame.draw.rect(win, colors[cell % len(colors)],
#                     (grid_size*(x+off_x), grid_size*(y+off_y), grid_size-1, grid_size-1))

# def collide(board, shape, offset):
#     off_x, off_y = offset
#     for y, row in enumerate(shape):
#         for x, cell in enumerate(row):
#             if cell and (x+off_x < 0 or x+off_x >= cols or y+off_y >= rows or board[y+off_y][x+off_x]):
#                 return True
#     return False

# def merge(board, shape, offset):
#     off_x, off_y = offset
#     for y, row in enumerate(shape):
#         for x, cell in enumerate(row):
#             if cell:
#                 board[y+off_y][x+off_x] = cell

# def clear_lines(board):
#     return [row for row in board if any(cell == 0 for cell in row)] + [[0]*cols]*(rows - len([row for row in board if any(cell == 0 for cell in row)]))

# def rotate(shape):
#     return list(zip(*shape[::-1]))

# board = [[0]*cols for _ in range(rows)]
# shape = random.choice(shapes)
# color = shapes.index(shape)+1
# pos = [cols//2-2, 0]

# running, fall_time = True, 0
# while running:
#     win.fill((30,30,30))
#     fall_time += clock.get_rawtime()
#     clock.tick(30)

#     if fall_time > 500:
#         pos[1] += 1
#         if collide(board, shape, pos):
#             pos[1] -= 1
#             merge(board, [[color if c else 0 for c in row] for row in shape], pos)
#             board = clear_lines(board)
#             shape = random.choice(shapes)
#             color = shapes.index(shape)+1
#             pos = [cols//2-2, 0]
#             if collide(board, shape, pos):
#                 running = False
#         fall_time = 0

#     for e in pygame.event.get():
#         if e.type == pygame.QUIT:
#             running = False
#         elif e.type == pygame.KEYDOWN:
#             p = pos[:]
#             if e.key == pygame.K_LEFT: p[0] -= 1
#             if e.key == pygame.K_RIGHT: p[0] += 1
#             if e.key == pygame.K_DOWN: p[1] += 1
#             if e.key == pygame.K_UP:
#                 new_shape = rotate(shape)
#                 if not collide(board, new_shape, pos): shape = new_shape
#             if not collide(board, shape, p): pos = p

#     draw_matrix(board, (0,0))
#     draw_matrix([[color if c else 0 for c in row] for row in shape], pos)
#     pygame.display.flip()

# pygame.quit()







