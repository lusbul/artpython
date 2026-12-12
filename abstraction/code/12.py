import turtle
from math import sin, cos, pi, radians, sqrt
import random

screen = turtle.Screen()
screen.setup(560, 560)
screen.title('Тканина з кольорових дуг')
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

def draw_scene():
    # Змінюйте ЗСУВ на 1 або 2: мотив залишиться, а ритм кольорів зміниться.
    ЗСУВ = 0
    КРОК = 96
    палітра = ["#294565", "#e5a337", "#ad3442", "#4f8c81", "#eddbb9"]
    фон = "#f4ede1"

    def чверть(x, y, r, початок, колір):
        кути = [radians(початок+90*i/20) for i in range(21)]
        дуга = [(x+r*cos(t), y+r*sin(t)) for t in кути]
        line([(x,y)]+дуга, колір, 1, колір)

    for ряд in range(4):
        for стовпець in range(4):
            x, y = -2*КРОК+стовпець*КРОК, -2*КРОК+ряд*КРОК
            rect(x, y, КРОК, КРОК, палітра[(ряд+2*стовпець+ЗСУВ)%5])
            # Поворот мотиву на 90° змінює кут, із якого виростає дуга.
            кут = (ряд+стовпець+2*ряд*стовпець)%4
            ox, oy = [(0,0),(КРОК,0),(КРОК,КРОК),(0,КРОК)][кут]
            for i, r in enumerate([.96,.71,.46,.21]):
                колір = палітра[(2*ряд+стовпець+i+1+ЗСУВ)%5]
                чверть(x+ox,y+oy,КРОК*r,90*кут,колір)

    # Вузька світла рамка відокремлює орнамент від фону.
    b = 2*КРОК+4
    line([(-b,-b),(b,-b),(b,b),(-b,b),(-b,-b)],фон,7)

draw_scene()
screen.update()
turtle.done()
