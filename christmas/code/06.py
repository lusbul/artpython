import turtle
from math import sin, cos, pi, radians, sqrt
import random

screen = turtle.Screen()
screen.setup(560, 560)
screen.title('Тепла рукавичка')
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

# Рукавичка з геометричним візерунком, натхненним вишивкою.
# Зміни колір основи або крок між ромбами.
MITTEN = "#b94462"
STEP = 33

def draw_scene():
    # Контур великого пальця та основної частини.
    outline = [(-77,-91),(-91,-53),(-120,-19),(-138,16),(-135,37),(-120,48),
               (-103,45),(-85,25),(-69,10),(-69,102),(-65,130),(-48,153),
               (-22,165),(10,168),(39,158),(62,135),(74,107),(76,20),(65,-42),
               (61,-91),(-77,-91)]
    line(outline,"#f2969e",4,MITTEN)
    line([(-78,-90),(-80,-134),(-73,-145),(56,-145),(65,-135),(62,-90),(-78,-90)],
         "#ecabb1",4,"#f4d2c6")
    for x in range(-70,61,11):
        line([(x,-97),(x,-137)],"#d7989e",2)
    line([(-74,-98),(58,-98)],"#fff0d7",3)
    line([(-73,-137),(56,-137)],"#fff0d7",3)
    # Дві смуги «стібків» із повторенням однакового ромба.
    for y in (-42,76):
        for x in (-41, -41+STEP, -41+2*STEP, -41+3*STEP):
            if -48 <= x <= 65:
                line([(x-9,y),(x,y+12),(x+9,y),(x,y-12),(x-9,y)],
                     "#ffe8ac",2, "#e8a067")
        line([(-58,y-18),(64,y-18)],"#f47b86",2)
        line([(-58,y+18),(64,y+18)],"#f47b86",2)
    # Центральна сніжинка: шість однакових променів.
    cx,cy = 3,16
    for k in range(6):
        a=k*pi/3
        line([(cx,cy),(cx+32*cos(a),cy+32*sin(a))],"#fff7dd",3)
        bx,by=cx+22*cos(a),cy+22*sin(a)
        for sign in (-1,1):
            b=a+sign*0.66
            line([(bx,by),(bx-10*cos(b),by-10*sin(b))],"#fff7dd",2)
    dot(cx,cy,5,"#ffe5a6")
    for x,y in [(-163,100),(-152,-95),(129,126),(154,20),(126,-104),(3,199)]:
        line([(x-7,y),(x+7,y)],"#a2d8db",2)
        line([(x,y-7),(x,y+7)],"#a2d8db",2)

draw_scene()
screen.update()
turtle.done()
