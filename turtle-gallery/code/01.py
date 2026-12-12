import turtle

screen = turtle.Screen()
screen.setup(520, 520)
screen.bgcolor("#10243a")
pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)
screen.tracer(0)

from math import sin, cos, pi, sqrt, radians
import random
random.seed(24)

def line(points, color="#f7c948", width=2, fill=None):
    pen.penup(); pen.goto(*points[0]); pen.pencolor(color); pen.pensize(width)
    if fill: pen.fillcolor(fill); pen.begin_fill()
    pen.pendown()
    for p in points[1:]: pen.goto(*p)
    if fill: pen.goto(*points[0]); pen.end_fill()
    pen.penup()

def dot(x,y,r,color):
    pen.penup(); pen.goto(x,y); pen.dot(2*r,color)

def ellipse(x,y,a,b,color,angle=0,fill=None,width=2):
    t=radians(angle)
    pts=[(x+a*cos(i*pi/30)*cos(t)-b*sin(i*pi/30)*sin(t),y+a*cos(i*pi/30)*sin(t)+b*sin(i*pi/30)*cos(t)) for i in range(61)]
    line(pts,color,width,fill)

def poly(x,y,r,n,color,angle=0,fill=None,width=2):
    pts=[(x+r*cos(radians(angle)+i*2*pi/n),y+r*sin(radians(angle)+i*2*pi/n)) for i in range(n+1)]
    line(pts,color,width,fill)

def rect(x,y,w,h,color):
    line([(x,y),(x+w,y),(x+w,y+h),(x,y+h),(x,y)],color,1,color)

# Соняшник. Спершу пелюстки, тоді насінини за золотим кутом.
ЗОЛОТИЙ_КУТ = 137.5
ЦЕНТР_Y = 20

# Листя і стебло позаду квітки.
line([(0, -43), (-7, -125), (-17, -199), (-18, -250)], "#57783b", 15)
line([(-9, -195), (-55, -166), (-131, -152), (-106, -194),
      (-76, -214), (-35, -213)], "#365d37", 2, "#365d37")
line([(-16, -211), (-67, -188), (-117, -161)], "#6c8d48", 2)
line([(-9, -221), (32, -175), (118, -174), (90, -215),
      (51, -233), (4, -229)], "#476b3c", 2, "#476b3c")
line([(-4, -225), (50, -205), (106, -181)], "#739752", 2)

# Два ряди пелюсток з невеликим зміщенням.
for ряд, пелюсток, відстань in [(0, 28, 143), (1, 26, 129)]:
    for i in range(пелюсток):
        кут = (i + ряд / 2) * 360 / пелюсток
        a = radians(кут)
        x, y = відстань * cos(a), ЦЕНТР_Y + відстань * sin(a)
        тон = (["#dc851e", "#e49725", "#eea42c"] if ряд == 0
               else ["#f4bb33", "#fcc74b", "#fbd35f"])[i % 3]
        ellipse(x, y, 53 - 5*ряд + i % 4, 12 + i % 3,
                "#bc6b16", кут, тон, 1)
        if ряд == 1:
            line([((відстань-14)*cos(a), ЦЕНТР_Y+(відстань-14)*sin(a)),
                  ((відстань+29)*cos(a), ЦЕНТР_Y+(відстань+29)*sin(a))],
                 "#f9d96d", 1)

# Темне осердя. Щоб побачити інший візерунок, змініть ЗОЛОТИЙ_КУТ.
dot(0, ЦЕНТР_Y, 107, "#57371f")
dot(-2, ЦЕНТР_Y + 2, 99, "#483326")
for i in range(580):
    кут = radians(i * ЗОЛОТИЙ_КУТ)
    r = 4.05 * sqrt(i)
    тон = ["#9f7447", "#62452e", "#cb9861", "#775337"][i % 4]
    dot(r * cos(кут), ЦЕНТР_Y + r * sin(кут), 1.8 + i % 3 * .22, тон)

screen.update()
turtle.done()
