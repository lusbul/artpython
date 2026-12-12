import turtle
from math import sin, cos, pi, radians, sqrt
import random

screen = turtle.Screen()
screen.setup(560, 560)
screen.title('Рівновага сітки')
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

# Після Мондріана: нерівномірна сітка та три основні кольори.
RED = "#bd3d34"
BLUE = "#234f89"
YELLOW = "#edbf43"
X_BOUNDARY = -42

def draw_scene():
    l,b=-211,-211
    r,t=211,211
    rect(l,b,422,422,"#fcf7e9")
    rect(X_BOUNDARY,26,r-X_BOUNDARY,t-26,RED)
    rect(l,b,X_BOUNDARY-l,121,BLUE)
    rect(140,b,r-140,103,YELLOW)
    for p,q in [((X_BOUNDARY,b),(X_BOUNDARY,t)),((l,26),(r,26)),
                ((l,-90),(X_BOUNDARY,-90)),((140,b),(140,26)),
                ((140,-108),(r,-108)),((l,107),(X_BOUNDARY,107))]:
        line([p,q],"#22232a",10)
    line([(l,b),(r,b),(r,t),(l,t),(l,b)],"#22232a",5)

draw_scene()
screen.update()
turtle.done()
