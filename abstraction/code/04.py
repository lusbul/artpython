import turtle
from math import sin, cos, pi, radians, sqrt
import random

screen = turtle.Screen()
screen.setup(560, 560)
screen.title('Біле на білому')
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

# За мотивами «Білого на білому». Теплий і холодний відтінки білого.
BACKDROP = "#f6edd8"
SHAPE_COLOR = "#fffdf4"
ANGLE = 17

def draw_scene():
    rect(-212,-212,424,424,BACKDROP)
    a=radians(ANGLE)
    pattern=[(-123,-123),(123,-123),(123,123),(-123,123)]
    vertices=[(-19+x*cos(a)-y*sin(a),16+x*sin(a)+y*cos(a)) for x,y in pattern]
    line(vertices,SHAPE_COLOR,1,SHAPE_COLOR)

draw_scene()
screen.update()
turtle.done()
