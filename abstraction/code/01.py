import turtle
from math import sin, cos, pi, radians, sqrt
import random

screen = turtle.Screen()
screen.setup(560, 560)
screen.title('Від дерева до форми')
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

# Знайомий силует → прості форми → власна композиція.
CANOPY_COLOR = "#327b70"

def draw_scene():
    for x in [-164,0,164]:
        rect(x-72,-151,144,302,"#fff9ed")
    # 1. Упізнаваний образ.
    line([(-164,-92),(-162,-34),(-164,29)],"#6d4c35",6)
    line([(-163,-39),(-198,3)],"#6d4c35",3)
    line([(-163,-30),(-124,18)],"#6d4c35",3)
    for x,y,r in [(-192,15,27),(-142,27,30),(-164,48,31),(-171,6,29)]:
        dot(x,y,r,CANOPY_COLOR)
    # 2. Лишаємо лише геометрію і ритм.
    rect(-5,-90,10,109,"#a4503a")
    rect(-41,-6,18,38,"#327b70")
    dot(0,43,31,CANOPY_COLOR)
    rect(21,-3,31,25,"#e4b849")
    # 3. Форми вже не мусять складатися в дерево.
    dot(149,64,41,"#327b70")
    line([(137,-53),(215,-29),(212,34),(132,8)],"#c4443f",1,"#c4443f")
    rect(113,-95,58,28,"#e4b849")
    line([(185,-97),(211,-97),(211,-69)],"#303540",4)

draw_scene()
screen.update()
turtle.done()
