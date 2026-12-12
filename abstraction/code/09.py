import turtle
from math import sin, cos, pi, radians, sqrt
import random

screen = turtle.Screen()
screen.setup(560, 560)
screen.title('Рельєф із простих форм')
screen.bgcolor("#f4ede1")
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

# Самостійна композиція за принципами геометричних рельєфів Василя Єрмилова.
# Змініть зсув: від нього залежить, наскільки деталі здаються піднятими.
ЗСУВ_ТІНІ = 10
ГЛИБИНА = 6
СИНІЙ = "#2b5272"
ТЕРАКОТА = "#ae523b"

def draw_scene():
    def площина(точки, тон):
        line(точки, тон, 1, тон)

    def диск(x, y, r, тон):
        dot(x, y, r, тон)

    # Для кожної деталі: тінь на основі, темний торець, лицьова площина.
    def пластина(точки, тон, бік, світло):
        площина([(x+ЗСУВ_ТІНІ, y-ЗСУВ_ТІНІ) for x,y in точки], "#91877a")
        площина([(x+ГЛИБИНА, y-ГЛИБИНА) for x,y in точки], бік)
        площина(точки, тон)
        line(точки[:2], світло, 2)

    def кільце(x, y, r):
        диск(x+ЗСУВ_ТІНІ, y-ЗСУВ_ТІНІ, r, "#898074")
        диск(x+ГЛИБИНА,y-ГЛИБИНА,r,"#8b4b36")
        диск(x,y,r,"#c37551")
        диск(x,y,r-7,"#aa523c")
        диск(x+2,y-2,r*.53,"#753c32")
        диск(x-1,y+1,r*.43,"#e0bc8c")
        дуга = [(x+(r-3)*cos(i*pi/36), y+(r-3)*sin(i*pi/36))
                for i in range(10,31)]
        line(дуга, "#eaa575", 2)

    # Плита з ледь помітною фактурою деревини.
    rect(-200,-204,420,416,"#d0c2ad")
    rect(-212,-190,418,412,"#958675")
    rect(-212,-190,408,412,"#d6c1a1")
    line([(-211,-190),(-211,221),(194,221)], "#f3dfbf", 3)
    for i in range(30):
        y = -171+i*13
        x = -188 + (i%5)*7
        line([(x,y),(x+67+i%8*3,y+1),(x+168,y+1)], "#cfb694", 1)
    for x,y in [(-189,199),(-189,-168),(174,199),(174,-168)]:
        диск(x+1,y-1,5.4,"#9c856d")
        диск(x,y,4,"#bb9e77")

    пластина([(-161,159),(-29,159),(-29,-150),(-161,-150)],
              СИНІЙ, "#1a3347", "#82a1b2")
    пластина([(-12,153),(154,153),(154,92),(-12,92)],
              "#e4d2ae", "#a99577", "#fbefcf")
    пластина([(-10,63),(152,63),(89,-154),(-10,-154)],
              "#b79872", "#7d6859", "#dfbe94")
    пластина([(-132,-29),(122,107),(144,67),(-110,-68)],
              ТЕРАКОТА, "#6b3432", "#e09868")
    кільце(33,-60,71)
    пластина([(-144,-89),(-80,-89),(-80,-129),(-144,-129)],
              "#e7cea5", "#9d8c75", "#fff1c7")

    # Малі кріплення підкреслюють масштаб і матеріальність деталей.
    for x,y in [(-138,135),(-50,135),(132,132),(103,68),(-116,-107),(86,-134)]:
        диск(x+1.5,y-1.5,3.8,"#625850")
        диск(x,y,2.8,"#e4cb9f")
        line([(x-1.8,y),(x+1.8,y)],"#6b5d52",1)

draw_scene()
screen.update()
turtle.done()
