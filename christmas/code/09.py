import turtle
from math import sin, cos, pi, radians, sqrt
import random

screen = turtle.Screen()
screen.setup(560, 560)
screen.title('Дзвіночок, що гойдається')
screen.bgcolor("#0d2437")
screen.tracer(0)
background = turtle.Turtle()
background.hideturtle()
foreground = turtle.Turtle()
foreground.hideturtle()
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

# Дзвіночок. Кут повороту змінюється за синусом.
SWING = 16

def draw_scene():
    for r, c in [(195,"#122e43"),(154,"#17384a"),(112,"#1c4052")]:
        dot(0,-10,r,c)
    for x,y,r in [(-160,128,4),(148,82,4),(-180,-26,3),(160,-115,3),(-113,-145,2),(91,145,3)]:
        dot(x,y,r,"#c3d8df")
    line([(0,260),(0,133)],"#cb9c68",6)
    line([(-130,196),(-71,211),(0,209),(73,212),(133,194)],"#56886a",5)
    for side in (-1,1):
        for i in range(7):
            x=side*(i*18+9);y=212-i*i*.35
            line([(x,y),(x+side*24,y+19)],"#416f5a",4)
            line([(x,y),(x+side*24,y-12)],"#6e9b71",3)
    dot(-25,195,8,"#c74455");dot(-12,191,7,"#ee6668");dot(0,195,8,"#b22f45")

def draw_motion(t):
    a=radians(SWING*sin(t*2*pi))
    def p(v):
        x,y=v
        return (x*cos(a)-y*sin(a),130+x*sin(a)+y*cos(a))
    def stroke(pts,c,w=2,f=None):
        line([p(v) for v in pts],c,w,f)
    def spot(x,y,r,c):
        dot(*p((x,y)),r,c)
    stroke([(0,-48),(5,-180)],"#ad7937",5)
    spot(5,-179,15,"#e3a74e")
    shape=[(-72,-154),(-50,-119),(-42,-71),(-33,-43),(-20,-22),(0,-14),(20,-22),(33,-43),(42,-71),(50,-119),(72,-154)]
    stroke(shape,"#ba7d33",3,"#e4aa51")
    stroke([(-59,-148),(-36,-103),(-29,-57),(-17,-35),(-4,-23),(-11,-52),(-13,-112),(-29,-148)],"#efc56c",1,"#efc56c")
    stroke([(72,-154),(50,-119),(42,-71),(33,-43),(20,-22),(24,-59),(28,-112),(47,-151)],"#b67835",1,"#b67835")
    stroke([(-72,-154),(-58,-163),(58,-163),(72,-154)],"#ca9041",3,"#edc878")
    stroke([(-3,-12),(-53,4),(-46,-27),(-1,-17),(48,-29),(53,4),(3,-12)],"#e85f63",2,"#b9364f")
    spot(0,-14,8,"#ef7673")

# Нерухомий фон малюємо один раз. У кожному кадрі стираємо
# лише рухомий шар і малюємо його знову для нового значення t.
from time import time

draw_scene()
pen = foreground
start = time()
PERIOD = 4.0

def frame():
    t = ((time()-start) % PERIOD) / PERIOD
    foreground.clear()
    draw_motion(t)
    screen.update()
    screen.ontimer(frame, 70)

frame()
turtle.done()
