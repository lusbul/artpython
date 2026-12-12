import turtle
from math import sin, cos, pi, radians, sqrt
import random

screen = turtle.Screen()
screen.setup(560, 560)
screen.title('Конструктивістська обкладинка')
screen.bgcolor("#f4ede1")
screen.tracer(0)
background = turtle.Turtle(visible=False)
foreground = turtle.Turtle(visible=False)
pen = background

def line(points, color="#fff", width=2, fill=None):
    if len(points) < 2:
        return
    pen.penup()
    pen.goto(*points[0])
    pen.pencolor(color)
    pen.pensize(width)
    if fill:
        pen.fillcolor(fill)
        pen.begin_fill()
    pen.pendown()
    for point in points[1:]:
        pen.goto(*point)
    if fill:
        pen.goto(*points[0])
        pen.end_fill()
    pen.penup()

def dot(x, y, r, color):
    pen.penup()
    pen.goto(x, y)
    pen.dot(2*r, color)

def ellipse(x, y, a, b, color, angle=0, fill=None, width=2):
    """Еліпс із точок, повернутий на заданий кут."""
    t = radians(angle)
    coords = []
    for i in range(29):
        u = i * 2*pi / 28
        X, Y = a*cos(u), b*sin(u)
        coords.append((x+X*cos(t)-Y*sin(t), y+X*sin(t)+Y*cos(t)))
    line(coords, color, width, fill)

def rect(x, y, w, h, color):
    line([(x,y), (x+w,y), (x+w,y+h), (x,y+h)], color, 1, color)

# Умовна конструктивістська обкладинка, а не копія реальної роботи.
# Похил змінює напрям руху всієї композиції.
ПОХИЛ = 0.62
ЧЕРВОНИЙ = "#bc352b"
ЧОРНИЙ = "#262b2a"
ПАПІР = "#f0e2c7"

def draw_scene():
    def полігон(точки, тон):
        line(точки, тон, 1, тон)

    def діагональ(x1, x2, y, ширина, колір):
        другий_y = y+(x2-x1)*ПОХИЛ
        полігон([(x1,y),(x2,другий_y),(x2,другий_y+ширина),
                 (x1,y+ширина)], колір)

    # Поле обкладинки та невелика палітурна тінь.
    rect(-188,-216,387,428,"#ae9f89")
    rect(-200,-203,389,426,"#a4734b")
    rect(-196,-199,381,418,ПАПІР)
    rect(-196,-199,13,418,"#d4be9b")

    # Велике коло врівноважує гострий діагональний акцент.
    dot(82,93,83,"#dbbf90")
    dot(77,98,76,ЧЕРВОНИЙ)
    dot(77,98,43,ПАПІР)
    dot(77,98,28,ЧОРНИЙ)
    полігон([(78,175),(166,175),(166,91),(78,91)],ЧЕРВОНИЙ)
    rect(148,105,9,61,"#d47e55")

    полігон([(-164,-145),(-105,-145),(-105,63),(-164,96)],ЧОРНИЙ)
    діагональ(-166,168,-128,40,ЧЕРВОНИЙ)
    діагональ(-164,165,-150,7,ЧОРНИЙ)
    діагональ(-146,157,-170,3,"#9b744e")
    полігон([(-111,-51),(-54,-17),(-54,104),(-111,70)], "#385e70")

    # Умовна типографіка: рядки, поля, ритм. Немає написів або літер.
    for i,w in enumerate((70,109,88,51)):
        rect(-163,176-i*13,w,5,ЧОРНИЙ)
    rect(-163,189,32,7,ЧЕРВОНИЙ)
    for i,w in enumerate((94,72,84,51,32)):
        rect(69,-74-i*12,w,4,"#614f42")
    for i in range(6):
        rect(-159+i*13,-177,6,13,ЧОРНИЙ if i%2 else ЧЕРВОНИЙ)
    for x,y in [(-173,200),(170,200),(170,-186),(-173,-186)]:
        line([(x-3,y),(x+3,y)],"#987b58",1)
        line([(x,y-3),(x,y+3)],"#987b58",1)

draw_scene()
screen.update()
turtle.done()
