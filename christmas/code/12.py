import turtle
from math import sin, cos, pi, radians, sqrt
import random

screen = turtle.Screen()
screen.setup(560, 560)
screen.title('Привіт від сніговика')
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

# Привіт від сніговика. Руку обертаємо навколо плеча.
SWING = 25

def draw_scene():
    for r,c in [(204,"#153954"),(164,"#1c4563"),(124,"#274f6c")]:
        dot(0,15,r,c)
    dot(-129,129,36,"#f3dfa9")
    for x,y,r in [(-179,174,3),(138,157,4),(116,85,2),(-96,70,3),(177,-20,4),(-162,-48,3),(46,191,2)]:
        dot(x,y,r,"#dbeaf1")
    line([(-260,-196),(-178,-170),(-83,-183),(16,-170),(114,-187),(260,-168),
           (260,-260),(-260,-260)],"#d6e8ef",1,"#d6e8ef")
    ellipse(0,-190,94,17,"#a8c0cd",0,"#a8c0cd",1)
    line([(-49,-50),(-112,-21),(-132,13)],"#846451",7)
    line([(-119,-9),(-140,-7)],"#846451",4)
    dot(0,-114,78,"#b8d1dc");dot(-8,-106,67,"#e5f2f3")
    dot(0,-40,61,"#b9d4dd");dot(-7,-33,52,"#edf6f6")
    dot(0,37,48,"#bfd5de");dot(-5,41,41,"#f4f8f5")
    line([(-44,4),(39,4),(52,15),(-40,19)],"#a93f54",2,"#ce5d68")
    line([(18,6),(41,-3),(59,-45),(38,-54),(26,-10)],"#a83a50",2,"#b74559")
    for y in (-42,-74,-110):dot(5,y,6,"#465967")
    dot(-15,51,5,"#283f50");dot(11,50,5,"#283f50")
    line([(-2,42),(40,33),(-5,32)],"#cc7849",2,"#e69652")
    for x,y in [(-19,28),(-13,23),(-4,21),(5,23),(13,26)]:dot(x,y,2.4,"#3a5061")
    line([(-50,72),(53,72),(46,82),(-45,82)],"#1a324d",1,"#1a324d")
    rect(-31,80,67,53,"#263e57");rect(-31,81,67,11,"#bf5263")

def draw_motion(t):
    a=radians(SWING*sin(2*pi*t))
    def p(q):
        x,y=q
        return (50+x*cos(a)-y*sin(a),-39+x*sin(a)+y*cos(a))
    for pts,w in [([(0,0),(48,27),(81,78)],7), ([(68,59),(87,58)],4),
                   ([(75,67),(67,91)],4), ([(80,75),(100,84)],4)]:
        line([p(v) for v in pts],"#8a654f",w)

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
