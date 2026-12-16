import turtle
from math import sin, cos, pi, radians, sqrt
import random

screen = turtle.Screen()
screen.setup(560, 560)
screen.title('Різдвяна свічка')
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

# Змінна t описує один повний цикл мерехтіння.
# Зміни відхилення полум’я, не рухаючи ґніт.
SWAY = 11

def draw_scene():
    # Підсвічник і теплий віск.
    ellipse(0,-106,93,24,"#ad7152",fill="#5c4c55",width=3)
    ellipse(0,-114,83,19,"#ca8856",fill="#7e5a54",width=3)
    ellipse(0,-108,81,17,"#dfae73",fill="#ad765a",width=2)
    line([(-45,39),(-45,-96),(-35,-105),(0,-109),(36,-104),(45,-96),
          (45,39),(-45,39)],"#c78665",3,"#f2c48b")
    line([(25,34),(25,-100),(36,-101),(43,-96),(43,35),(25,34)],"#e2a36f",1,"#e6a46d")
    ellipse(0,39,45,11,"#deaa78",fill="#ffe2a7",width=3)
    for x,y,L in [(-32,38,35),(-19,37,20),(13,37,29),(36,38,43)]:
        line([(x,y),(x,y-L)],"#ffdfaa",5)
        dot(x,y-L,2.5,"#ffdfaa")
    line([(0,43),(1,54),(5,60)],"#614451",4)
    # Ялинові гілочки під тарілкою.
    for sign in (-1,1):
        line([(sign*34,-120),(sign*151,-147)],"#7e7659",2)
        for i in range(6):
            x,y=sign*(51+16*i),-122-4*i
            line([(x,y),(x-8*sign,y+19),(x+6*sign,y+6)],"#438b76",2)
            line([(x,y),(x+2*sign,y-17),(x+13*sign,y-9)],"#75ad80",2)
    for x,y in [(-65,-143),(-54,-148),(-56,-137),(71,-140),(80,-141),(78,-132)]:
        dot(x,y,4,"#e25e66")

def draw_motion(t):
    a=2*pi*t
    offset=SWAY*sin(a)
    height=59+5*cos(2*a)
    # Кільця світла на задньому плані, полум’я та його світла серцевина.
    ellipse(0,89,56+3*cos(a),63+2*cos(a),"#6d575d",width=1)
    ellipse(0,89,43+2*cos(a),49+3*cos(a),"#ae775e",width=1)
    line([(0,56),(-14,62),(-20,76),(-17,93),(offset-6,105),
          (offset,56+height),(offset+8,100),(19,82),(19,69),(11,61),(0,56)],
         "#ff8756",2,"#ffbd68")
    line([(1,59),(-7,66),(-8,77),(offset*.6,97),(8,77),(9,67),(1,59)],
         "#ffde8e",1,"#fff4be")
    for i,(x,y) in enumerate([(-67,92),(62,112),(-47,130),(43,145)]):
        s=3+2*cos(a+i)
        line([(x-s,y),(x+s,y)],"#e8c68e",1.6)
        line([(x,y-s),(x,y+s)],"#e8c68e",1.6)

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
