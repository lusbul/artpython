import turtle
from math import sin, cos, pi, radians, sqrt
import random

screen = turtle.Screen()
screen.setup(560, 560)
screen.title('Гірлянда в сутінках')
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

# Гірлянда. Індекс лампочки визначає фазу її миготіння.
BULB_COUNT = 11
PALETTE = ["#e76f67", "#f7c16b", "#75bb9e", "#81c8e2"]

def scene_point(i):
    x = -225 + i*450/(BULB_COUNT-1)
    y = 96 + 76*(x/225)**2
    return x, y

def draw_scene():
    rect(-206,-152,412,294,"#3b4658")
    rect(-178,-131,356,250,"#102c47")
    for x,y,r in [(-144,82,3),(-73,85,5),(94,66,3),(125,94,4),(-28,34,3),(41,90,5)]:
        dot(x,y,r,"#ccdfec")
    line([(-178,-60),(-120,-47),(-68,-68),(13,-51),(84,-60),(178,-39),
          (178,-131),(-178,-131)],"#304f67",2,"#304f67")
    rect(-6,-132,12,250,"#576273")
    rect(-179,-7,358,10,"#576273")
    rect(-220,-159,440,12,"#6f685f")
    line([scene_point(i/3) for i in range((BULB_COUNT-1)*3+1)],"#5b8c72",4)

def draw_motion(t):
    for i in range(BULB_COUNT):
        x,y=scene_point(i)
        scene_color = PALETTE[i%len(PALETTE)]
        intensity = (1+sin(2*pi*(t-i*.13)))/2
        line([(x,y),(x,y-13)],"#507364",3)
        rect(x-5,y-16,10,7,"#5f6a64")
        if intensity > .63:
            dot(x,y-26,14+8*intensity,"#38525f")
            ellipse(x,y-25,9,12,scene_color,0,scene_color,1)
            dot(x-2,y-22,3,"#fff1cb")
        else:
            ellipse(x,y-25,9,12,scene_color,0,"#374655",1)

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
