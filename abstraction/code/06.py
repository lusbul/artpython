import turtle
from math import sin, cos, pi, radians, sqrt
import random

screen = turtle.Screen()
screen.setup(560, 560)
screen.title('Ритм Бродвею')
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

# Міський ритм за мотивами Broadway Boogie Woogie.
КРОК = 18
АКЦЕНТИ = ["#d3483c","#345a99","#f8f2db"]

def draw_scene():
    rect(-210,-210,420,420,"#faf1d9")
    xs=[-177,-81,30,132,190]
    ys=[-161,-66,34,131,177]
    for x in xs:
        rect(x-8,-210,16,420,"#f0c54d")
    for y in ys:
        rect(-210,y-8,420,16,"#f0c54d")
    for i,x in enumerate(xs):
        for j,y in enumerate(range(-196,201,КРОК)):
            if (j+2*i)%4==0:
                rect(x-8,y-5,16,11,АКЦЕНТИ[(i+j)%len(АКЦЕНТИ)])
    for i,y in enumerate(ys):
        for j,x in enumerate(range(-197,201,КРОК)):
            if (2*j+i)%5 in (0,1):
                rect(x-5,y-8,11,16,АКЦЕНТИ[(2*i+j)%len(АКЦЕНТИ)])
    rect(-63,53,75,60,"#e8bc40")
    rect(55,-41,57,61,"#345a99")
    rect(146,-145,26,58,"#d3483c")

draw_scene()
screen.update()
turtle.done()
