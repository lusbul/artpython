import turtle
from math import sin, cos, pi, radians, sqrt
import random

screen = turtle.Screen()
screen.setup(560, 560)
screen.title('Різдвяний вінок')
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

# Різдвяний вінок із гілочок, ягід і червоної стрічки.
# Спробуй змінити кількість гілочок або колір стрічки.
BRANCHES = 24
RIBBON = "#ed5a70"

def draw_scene():
    random.seed(5)
    rng = random
    ellipse(0, 8, 123, 119, "#224942", width=14)
    greens = ("#338773", "#5eb496", "#2e705a", "#9acca0")
    for i in range(BRANCHES):
        a = 2*pi*i/BRANCHES
        x, y = 118*cos(a), 8 + 116*sin(a)
        # Гілочка й короткі голочки вздовж неї.
        dx, dy = -sin(a), cos(a)
        line([(x-20*dx, y-20*dy), (x+25*dx, y+25*dy)], "#c49867", 2)
        for j in range(-2, 3):
            s = j*8
            sx, sy = x+s*dx, y+s*dy
            for side in (-1, 1):
                reach = rng.randint(16, 27)
                line([(sx, sy), (sx+12*dx+side*reach*cos(a),
                                  sy+12*dy+side*reach*sin(a))],
                     greens[(i+j+side)%4], 3)
        if i % 3 == 0:
            for bx, by in ((0, 0), (10, 1), (4, 9)):
                dot(x+bx, y+by, 5, "#db5064")
                dot(x+bx-1, y+by+1, 1.4, "#ffd0be")
    # Бант, хвости стрічки й вузол.
    line([(-8,-105),(-27,-140),(-26,-164),(-43,-154),(-52,-172),
          (-50,-137),(-26,-105),(-8,-105)], "#a93054", 3, "#ce4663")
    line([(9,-105),(34,-129),(49,-167),(31,-158),(23,-177),
          (14,-140),(-4,-111),(9,-105)], "#a93054", 3, "#de4963")
    line([(-3,-109),(-43,-79),(-62,-83),(-65,-99),(-52,-120),
          (-31,-121),(-3,-109)], "#a93054", 3, RIBBON)
    line([(3,-109),(43,-79),(62,-83),(65,-99),(52,-120),
          (31,-121),(3,-109)], "#a93054", 3, RIBBON)
    for s in (-1,1):
        line([(s*12,-108),(s*35,-100),(s*49,-98)], "#ffafb0", 2)
    ellipse(0,-106,12,13,"#a93054",fill="#fb8290",width=3)
    for x,y in [(-177,118),(173,104),(-156,-100),(177,-105),(4,177)]:
        line([(x-6,y),(x+6,y)], "#ebcd8f", 2)
        line([(x,y-6),(x,y+6)], "#ebcd8f", 2)

draw_scene()
screen.update()
turtle.done()
