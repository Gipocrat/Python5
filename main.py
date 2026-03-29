import turtle
import time
import random


HEIGHT = 500
WIDTH = 500
COLORS = ['red', 'green', 'blue', 'orange', 'yellow', 'black', 'purple', 'pink', 'brown', 'cyan']


def get_number_of_racers():
    while True:
        racers = input("Введите кол-во черепах: ")
        if racers.isdigit():
            racers = int(racers)
        else:
            print("Вы ввели не число")
            continue
        if racers >=2 and racers <=10:
            print("Кол-во черепах подходящее")
            return racers
        else: 
            print("Кол-во черепах должно быть от 2 до 10")
            continue


def init_turtle():
    screen = turtle.Screen()
    screen.setup(WIDTH, HEIGHT)
    screen.title('БЕГ ЖЕСТКИХ ЧЕРЕПАХ')
    time.sleep(5)


def create_turtle(colors):
    ready_tutrles = []
    spacing = WIDTH // (len(colors)+1)
    for index, color in enumerate(colors):
        t = turtle.Turtle()
        t.color(color)
        t.left(90)
        t.shape("turtle")
        t.penup()
        t.setpos(-WIDTH // 2+(index+1) * spacing, -HEIGHT // 2+20)
        t.pendown()
        ready_tutrles.append(t)
    return(ready_tutrles)


def race(colors):
    ready_tutrles = create_turtle(colors)
    while True:
        for racer in ready_tutrles:
            dictance = random.randrange(1, 20)
            racer.forward(dictance)
            x,y = racer.pos()
            if y >= HEIGHT // 2 -10:
                return colors[ready_tutrles.index(racer)]


def main():
    racers = get_number_of_racers()
    init_turtle()
    random.shuffle(COLORS)
    colors = COLORS[:racers]
    print(f"Победила черепаха: {race(colors)} цвета")
    time.sleep(3)


if __name__ == '__main__':
    main()  