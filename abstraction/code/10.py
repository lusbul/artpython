import turtle
from math import sin, cos, pi, radians, sqrt
import random

screen = turtle.Screen()
screen.setup(560, 560)
screen.title('Конструктивістська обкладинка')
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

# Умовна конструктивістська обкладинка, а не копія реальної роботи.
# Похил змінює напрям руху всієї композиції.
SLOPE = 0.62
RED = "#bc352b"
BLACK = "#262b2a"
PAPER = "#f0e2c7"

def draw_scene():
    def polygon_shape(scene_points, shade):
        line(scene_points, shade, 1, shade)

    def diagonal(x1, x2, y, scene_width, scene_color):
        second_y = y+(x2-x1)*SLOPE
        polygon_shape([(x1,y),(x2,second_y),(x2,second_y+scene_width),
                 (x1,y+scene_width)], scene_color)

    # Поле обкладинки та невелика палітурна тінь.
    rect(-188,-216,387,428,"#ae9f89")
    rect(-200,-203,389,426,"#a4734b")
    rect(-196,-199,381,418,PAPER)
    rect(-196,-199,13,418,"#d4be9b")

    # Велике коло врівноважує гострий діагональний акцент.
    dot(82,93,83,"#dbbf90")
    dot(77,98,76,RED)
    dot(77,98,43,PAPER)
    dot(77,98,28,BLACK)
    polygon_shape([(78,175),(166,175),(166,91),(78,91)],RED)
    rect(148,105,9,61,"#d47e55")

    polygon_shape([(-164,-145),(-105,-145),(-105,63),(-164,96)],BLACK)
    diagonal(-166,168,-128,40,RED)
    diagonal(-164,165,-150,7,BLACK)
    diagonal(-146,157,-170,3,"#9b744e")
    polygon_shape([(-111,-51),(-54,-17),(-54,104),(-111,70)], "#385e70")

    # Умовна типографіка: рядки, поля, ритм. Немає написів або літер.
    for i,w in enumerate((70,109,88,51)):
        rect(-163,176-i*13,w,5,BLACK)
    rect(-163,189,32,7,RED)
    for i,w in enumerate((94,72,84,51,32)):
        rect(69,-74-i*12,w,4,"#614f42")
    for i in range(6):
        rect(-159+i*13,-177,6,13,BLACK if i%2 else RED)
    for x,y in [(-173,200),(170,200),(170,-186),(-173,-186)]:
        line([(x-3,y),(x+3,y)],"#987b58",1)
        line([(x,y-3),(x,y+3)],"#987b58",1)

draw_scene()
screen.update()
turtle.done()
