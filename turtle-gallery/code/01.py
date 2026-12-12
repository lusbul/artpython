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
GOLDEN_ANGLE = 137.5
CENTER_Y = 20

# Листя і стебло позаду квітки.
line([(0, -43), (-7, -125), (-17, -199), (-18, -250)], "#57783b", 15)
line([(-9, -195), (-55, -166), (-131, -152), (-106, -194),
      (-76, -214), (-35, -213)], "#365d37", 2, "#365d37")
line([(-16, -211), (-67, -188), (-117, -161)], "#6c8d48", 2)
line([(-9, -221), (32, -175), (118, -174), (90, -215),
      (51, -233), (4, -229)], "#476b3c", 2, "#476b3c")
line([(-4, -225), (50, -205), (106, -181)], "#739752", 2)

# Два ряди пелюсток з невеликим зміщенням.
for row, petal_count, distance in [(0, 28, 143), (1, 26, 129)]:
    for i in range(petal_count):
        scene_angle = (i + row / 2) * 360 / petal_count
        a = radians(scene_angle)
        x, y = distance * cos(a), CENTER_Y + distance * sin(a)
        shade = (["#dc851e", "#e49725", "#eea42c"] if row == 0
               else ["#f4bb33", "#fcc74b", "#fbd35f"])[i % 3]
        ellipse(x, y, 53 - 5*row + i % 4, 12 + i % 3,
                "#bc6b16", scene_angle, shade, 1)
        if row == 1:
            line([((distance-14)*cos(a), CENTER_Y+(distance-14)*sin(a)),
                  ((distance+29)*cos(a), CENTER_Y+(distance+29)*sin(a))],
                 "#f9d96d", 1)

# Темне осердя. Щоб побачити інший візерунок, змініть ЗОЛОТИЙ_КУТ.
dot(0, CENTER_Y, 107, "#57371f")
dot(-2, CENTER_Y + 2, 99, "#483326")
for i in range(580):
    scene_angle = radians(i * GOLDEN_ANGLE)
    r = 4.05 * sqrt(i)
    shade = ["#9f7447", "#62452e", "#cb9861", "#775337"][i % 4]
    dot(r * cos(scene_angle), CENTER_Y + r * sin(scene_angle), 1.8 + i % 3 * .22, shade)

screen.update()
turtle.done()
