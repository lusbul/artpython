import turtle
from math import sin, cos, pi, radians, sqrt
import random

screen = turtle.Screen()
screen.setup(560, 560)
screen.title('Місто з діагоналей')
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

# Місто з діагоналей. Вільна композиція за мотивами авангарду.
# Зміни КРОК_ВІКОН, щоб змінити ритм фасадів.
WINDOW_SPACING = 21
DARK = "#272238"
BLUE = "#22548d"
RED = "#b94040"
YELLOW = "#e5ae44"

def draw_scene():
    def polygon(scene_points, scene_color, outline=DARK):
        line(scene_points + [scene_points[0]], outline, 2, scene_color)

    # Тріщина перспективи: наче погляд із трамвая на перехрестя.
    polygon([(-223,-104),(-91,-147),(201,88),(183,137)], "#ddd1bd")
    polygon([(-196,137),(-167,175),(231,-109),(164,-156)], "#e5d8c5")
    polygon([(-212,-164),(-178,-196),(185,-171),(227,-116)], "#b9a990")
    # Три фасади різної висоти, накладені один на один.
    polygon([(-193,-158),(-169,59),(-94,135),(-75,-86)], BLUE)
    polygon([(-169,59),(-124,77),(-48,154),(-94,135)], "#9bb4bf")
    polygon([(-105,-132),(-75,108),(22,181),(43,-67)], RED)
    polygon([(-75,108),(-34,114),(64,180),(22,181)], "#e38f61")
    polygon([(9,-123),(32,71),(157,143),(151,-59)], YELLOW)
    polygon([(151,-59),(157,143),(194,101),(189,-85)], "#bb792c")
    # Перехресні кольорові промені вирізають площини, наче колаж.
    polygon([(-210,-26),(-173,-12),(160,-129),(121,-148)], "#4d7881")
    polygon([(-61,-194),(53,-44),(221,56),(191,21),(4,-192)], "#c45e49")
    polygon([(-42,-166),(13,-93),(117,-43),(60,-119)], "#f3de97")
    polygon([(111,-172),(146,-117),(223,-80),(191,-132)], "#2e4057")
    # Один цикл утворює впізнаваний ритм вікон.
    for y in range(21,108,WINDOW_SPACING):
        line([(-159+y*.10,y-35),(-130+y*.10,y-13)], "#f4e1b5", 5)
        line([(-58+y*.13,y-12),(-15+y*.13,y+14)], "#f4d2a1", 5)
        line([(59+y*.04,y-4),(132+y*.04,y+40)], "#47334a", 4)
    line([(-204,-182),(116,148)], DARK, 3)
    line([(-199,127),(203,-161)], DARK, 2)
    line([(-186,-164),(-40,-176),(184,-161)], "#f1c673", 4)
    dot(165,169,8,RED)
    dot(194,185,4,BLUE)

draw_scene()
screen.update()
turtle.done()
