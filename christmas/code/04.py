import turtle
from math import sin, cos, pi, radians, sqrt
import random

screen = turtle.Screen()
screen.setup(560, 560)
screen.title('Пряниковий будиночок')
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

# Пряниковий будиночок: змініть кольори цукерок або їхню кількість.
CANDIES = ["#d25368", "#5eac97", "#e8ad56"]

def draw_scene():
    random.seed(8)
    rng = random
    icing, dough, shadow = "#fff2d2", "#aa6145", "#703d40"
    for i in range(53):
        x,y = rng.randint(-250,250),rng.randint(-161,246)
        if abs(x)>155 or y>140:
            dot(x,y,rng.choice([1,1.7,2.5]),rng.choice(["#527485","#a8c2bf","#d1dfd4"]))
    ellipse(0,-171,214,46,"#6d94a7",0,"#7fa7b2",1)
    ellipse(-13,-155,190,37,"#adcdd1",0,"#c7dfdb",1)
    ellipse(6,-146,152,13,"#adc2ba",0,"#adc2ba",1)

    # Спочатку дальня стіна і дах, потім передній фасад.
    line([(96,-133),(157,-110),(158,48),(96,14)], "#6e4040", 4, "#824c42")
    line([(101,15),(161,51),(38,168),(-13,142)], "#5e353b", 4, "#925045")
    line([(99,14),(161,51)], "#edd2aa", 8)
    line([(112,-128),(151,-111)], "#e8c49b", 4)
    rect(84, 91, 25, 53, "#963f40")
    rect(80, 139, 34, 7, icing)
    for j in range(3): 
        line([(88,102+j*11),(105,102+j*11)], "#6f3e3d", 2)

    line([(-132,-130),(103,-130),(103,5),(-13,138),(-132,5)], shadow,4,dough)
    line([(-144,9),(-13,158),(113,13)], shadow,18)
    line([(-142,16),(-13,156),(111,17)], icing,9)
    for i in range(18):
        t = i / 17
        x = -141 + 253*t
        y = 16 + 139 * (1 - abs(2*t-1))
        r = 4.2 if i % 2 else 5.2
        dot(x,y-6,r,icing)
        if i % 2 == 0: dot(x,y-13,3.6,CANDIES[(i//2)%len(CANDIES)])

    # Двері й вікна обводимо глазур'ю, ніби з кондитерського мішка.
    def window(x,y):
        rect(x-24,y-20,48,41,icing)
        rect(x-19,y-15,38,31,"#f9bd65")
        line([(x-18,y),(x+18,y)], "#885647",3)
        line([(x,y-14),(x,y+15)], "#885647",3)
        for dx in (-12,12): dot(x+dx,y-24,3,"#d25368")
    window(-88,-47); window(63,-47)
    ellipse(-12,-79,23,33,icing,0,icing,1)
    rect(-35,-130,46,49,icing)
    ellipse(-12,-82,17,27,"#593744",0,"#593744",1)
    rect(-29,-130,34,48,"#593744")
    dot(-1,-100,2.6,"#efb456")
    dot(-12,75,19,icing)
    dot(-12,75,14,"#4d7b69")
    for i in range(6):
        a = i*pi/3
        dot(-12+11*cos(a),75+11*sin(a),2.6,"#cf5b6b")
    dot(-12,75,5,"#e4aa60")

    for i,x in enumerate(range(-120,104,16)):
        dot(x,-124,4.5,CANDIES[i%len(CANDIES)])
    line([(-130,-134),(-78,-133),(-29,-134),(10,-134),(60,-133),(102,-132)],icing,5)
    for x, side in [(-169,-1),(177,1)]:
        a = [(x,-150),(x,-70),(x-4*side,-61),(x-13*side,-60),(x-19*side,-69)]
        line(a,"#a34e60",9)
        for y in range(-143,-75,12): line([(x-3,y-1),(x+3,y+2)],icing,3)

draw_scene()
screen.update()
turtle.done()
