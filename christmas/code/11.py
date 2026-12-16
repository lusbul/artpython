import turtle
from math import sin, cos, pi, radians, sqrt
import random

screen = turtle.Screen()
screen.setup(560, 560)
screen.title('Різдвяний потяг')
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

# Різдвяний потяг. Усе, що належить потягу, має спільний зсув x.
LOOP_LENGTH = 850

def draw_scene():
    for r, c in [(206,"#13364e"),(171,"#193d54"),(134,"#234860")]:
        dot(70,97,r,c)
    dot(115,151,33,"#f1d49c")
    for x,y,r in [(-136,168,4),(-98,101,3),(-35,198,3),(24,140,3),(203,158,3)]:
        dot(x,y,r,"#efe3c5")
    line([(-260,-61),(-188,-37),(-134,-48),(-42,-27),(29,-51),
          (112,-30),(169,-46),(260,-21),(260,-260),(-260,-260)],"#aac5d2",2,"#aac5d2")
    line([(-260,-102),(-174,-83),(-63,-91),(50,-72),(150,-81),(260,-64),
          (260,-260),(-260,-260)],"#dbe9eb",2,"#dbe9eb")
    for x,y in [(-211,-58),(-133,-72),(178,-60),(219,-56)]:
        rect(x-3,y-8,6,24,"#4c6668")
        for i in range(3):
            w=26-i*5;h=y+15+i*23
            line([(x-w,h),(x,h+37),(x+w,h)],"#416b67",2,"#416b67")
    line([(-260,-158),(260,-158)],"#73888e",6)
    line([(-260,-180),(260,-180)],"#73888e",6)
    for x in range(-250,260,28):
        line([(x,-149),(x-8,-187)],"#9a9285",4)

def draw_motion(t):
    x = -330 + LOOP_LENGTH*t
    def box(a,y,w,h,c):rect(x+a,y,w,h,c)
    def circle(a,y,r,c):dot(x+a,y,r,c)
    for a,c in [(-188,"#9a3347"),(-94,"#387363"),(0,"#a23848")]:
        box(a,-139,80,42,c);box(a-3,-101,86,8,"#f2bd67")
        for j in (13,39,63):box(a+j,-123,10,14,"#ffe6a1")
        for j in (17,60):
            circle(a+j,-145,12,"#25404e");circle(a+j,-145,4,"#eeaf60")
            u=t*16*pi
            line([(x+a+j-8*cos(u),-145-8*sin(u)),(x+a+j+8*cos(u),-145+8*sin(u))],"#9b7660",1)
    box(70,-130,16,16,"#c44b4d")
    box(13,-99,37,31,"#ac414c");box(8,-71,48,7,"#f0c176")
    box(24,-92,16,14,"#ffe5a2");box(60,-99,9,24,"#5f484a")
    circle(87,-122,7,"#ffe39b")
    for i in range(4):
        phase=(t*3+i*.25)%1
        circle(63-34*phase,-68+72*phase,5+7*phase,["#9caab4","#bcc7ca","#dbe3e1","#e2e7e3"][i])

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
