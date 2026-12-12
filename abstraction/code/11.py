import turtle
from math import sin, cos, pi, radians, sqrt
import random

screen = turtle.Screen()
screen.setup(560, 560)
screen.title('Електричні кола')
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
    # Змінюйте КУТ, щоб зсунути кольорові межі всіх кілець.
    КУТ = -18
    фон, туш = "#f4ede1", "#202848"

    def сектор(x, y, зовні, всередині, початок, розмах, колір):
        a = [radians(початок + розмах*i/24) for i in range(25)]
        край = [(x+зовні*cos(t), y+зовні*sin(t)) for t in a]
        отвір = [(x+всередині*cos(t), y+всередині*sin(t)) for t in reversed(a)]
        line(край+отвір, колір, 1, колір)

    def диск(x, y, s, кут, кольори):
        центр, синій, червоний, жовтий, зелений = кольори
        dot(x, y, 20*s, центр)
        for i, (r, p, q) in enumerate([
            (50, синій, жовтий), (78, червоний, зелений),
            (106, жовтий, синій), (128, зелений, червоний)
        ]):
            a = КУТ+кут+i*32
            inner = (r-24)*s
            сектор(x,y,r*s,inner,a,140,p)
            сектор(x,y,r*s,inner,a+140,105,q)
            сектор(x,y,r*s,inner,a+245,103,p)

    # Різний масштаб і порядок накладання задають ритм композиції.
    rect(-207, -207, 414, 414, "#e9dcca")
    line([(-207,75),(207,75)], "#cfa998", 2)
    line([(-108,-207),(-108,207)], "#baaaa2", 2)
    диск(-76,46,.92,40,(туш,"#2f5998","#bd3435","#edae36","#348880"))
    диск(86,-64,.81,5,("#e9ad39",туш,"#d14e41","#e2a539","#3c8f85"))
    диск(111,106,.48,105,("#aa302f","#405aa0","#d45743","#f2ba4a","#2b776a"))
    диск(-127,-128,.42,-25,("#efb333","#294775","#bc3b40","#e4a438","#3b8c81"))
    dot(182,-167,9,"#bd3435")
    dot(-173,166,7,фон)

draw_scene()
screen.update()
turtle.done()
