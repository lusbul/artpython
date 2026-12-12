import turtle
from math import sin, cos, pi, radians, sqrt
import random

screen = turtle.Screen()
screen.setup(560, 560)
screen.title('Гірлянда в сутінках')
screen.bgcolor("#0d2437")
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

# Гірлянда. Індекс лампочки визначає фазу її миготіння.
ЛАМПОЧОК = 11
ПАЛІТРА = ["#e76f67", "#f7c16b", "#75bb9e", "#81c8e2"]

def точка(i):
    x = -225 + i*450/(ЛАМПОЧОК-1)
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
    line([точка(i/3) for i in range((ЛАМПОЧОК-1)*3+1)],"#5b8c72",4)

def draw_motion(t):
    for i in range(ЛАМПОЧОК):
        x,y=точка(i)
        колір = ПАЛІТРА[i%len(ПАЛІТРА)]
        сила = (1+sin(2*pi*(t-i*.13)))/2
        line([(x,y),(x,y-13)],"#507364",3)
        rect(x-5,y-16,10,7,"#5f6a64")
        if сила > .63:
            dot(x,y-26,14+8*сила,"#38525f")
            ellipse(x,y-25,9,12,колір,0,колір,1)
            dot(x-2,y-22,3,"#fff1cb")
        else:
            ellipse(x,y-25,9,12,колір,0,"#374655",1)

# Нерухомий фон малюємо один раз. У кожному кадрі стираємо
# лише рухомий шар і малюємо його знову для нового значення t.
from time import monotonic

draw_scene()
pen = foreground
початок = monotonic()
ПЕРІОД = 4.0

def кадр():
    t = ((monotonic()-початок) % ПЕРІОД) / ПЕРІОД
    foreground.clear()
    draw_motion(t)
    screen.update()
    screen.ontimer(кадр, 70)

кадр()
turtle.done()
