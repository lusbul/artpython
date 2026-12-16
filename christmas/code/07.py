import turtle
from math import sin, cos, pi, radians, sqrt
import random

screen = turtle.Screen()
screen.setup(560, 560)
screen.title('Сніг за вікном')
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

# За чотири секунди кожна сніжинка долає повне коло по висоті.
# Зміни кількість сніжинок, щоб влаштувати хуртовину.
FLAKES = 36

def draw_scene():
    # Нічне небо, місяць і далекі ялини.
    rect(-166,-143,332,286,"#607d92")
    rect(-151,-129,302,258,"#214e6d")
    dot(93,77,28,"#fbe5b2")
    dot(105,85,26,"#214e6d")
    line([(-150,-92),(-105,-76),(-54,-79),(-14,-58),(54,-62),(111,-80),
          (150,-66),(150,-127),(-150,-127),(-150,-92)],"#accdd8",2,"#bcd9e3")
    for x,y,h in [(-107,-94,87),(-68,-86,69),(72,-87,79),(112,-95,96),(135,-99,57)]:
        for j in range(3):
            top = y+h-j*h*.24
            w = h*(.18+j*.08)
            line([(x,top),(x-w,top-h*.44),(x+w,top-h*.44),(x,top)],
                 "#2c695f",2,"#3c8072")
        rect(x-2,y-7,4,15,"#996a5a")
    line([(-151,-116),(-105,-103),(-29,-115),(33,-98),(100,-111),(151,-104),
          (151,-129),(-151,-129),(-151,-116)],"#e4f2ef",2,"#deeeed")
    rect(-179,-153,358,12,"#b47761")
    rect(-182,-159,364,8,"#deae86")
    for x in [-182,182]:
        line([(x,-157),(x,143)],"#926952",5)

def draw_motion(t):
    random.seed(71)
    rng = random
    for i in range(FLAKES):
        xx, phase, r = rng.uniform(-144,144), rng.random(), rng.uniform(1.3,3.4)
        x = xx + 4*sin(2*pi*(t+phase))
        y = 125 - ((t+phase)%1)*250
        # Малюємо сніг лише всередині скла і не поверх рам.
        if abs(x)>8 and abs(y)>8:
            dot(x,y,r,("#e9f8fc","#b4d7eb","#ffffff")[i%3])
    rect(-6,-130,12,260,"#b98267")
    rect(-151,-6,302,12,"#c38c70")
    line([(-3,-129),(-3,129)],"#e8b696",2)
    line([(-150,3),(150,3)],"#e8b696",2)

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
