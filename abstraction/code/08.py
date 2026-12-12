import turtle
from math import sin, cos, pi, radians, sqrt
import random

screen = turtle.Screen()
screen.setup(560, 560)
screen.title('Сценічний костюм')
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

# Сценічний костюм. Сучасний ескіз, натхнений авангардною сценографією.
# Зміни КУТ_КРИЛА: додатне число підіймає синю частину костюма.
WING_ANGLE = 0
DARK = "#30283c"
BLUE = "#315d91"
RED = "#b84145"
YELLOW = "#e7b348"

def draw_scene():
    def polygon(scene_points, scene_color, outline=DARK):
        line(scene_points + [scene_points[0]], outline, 2.3, scene_color)

    # Сліди прожекторів і еліпс сцени.
    polygon([(-203,181),(-172,195),(117,-170),(37,-183)], "#e8d9c6", "#dfd0be")
    polygon([(178,187),(203,170),(-24,-178),(-95,-179)], "#eedbb9", "#e9d7b5")
    ellipse(0,-160,164,34,"#bca993",fill="#e4d4be",width=2)
    ellipse(0,-160,122,18,"#c6b6a6",width=2)
    # Костюм будується великими площинами, а не контуром тіла.
    polygon([(-33,70),(-73,126),(-192,81+WING_ANGLE),(-112,24),(-49,33)], BLUE)
    polygon([(-73,126),(-166,126+WING_ANGLE),(-192,81+WING_ANGLE),(-118,96)], "#6b8eb0")
    polygon([(22,73),(99,130),(189,48),(113,38),(52,14)], RED)
    polygon([(99,130),(149,123),(189,48),(135,74)], "#da765d")
    polygon([(-32,90),(25,94),(62,24),(46,-23),(-24,-57),(-60,6)], YELLOW)
    polygon([(-32,90),(3,40),(-26,-9),(-60,6)], "#2b4868")
    polygon([(3,40),(25,94),(62,24),(25,5)], "#f1cd74")
    polygon([(-28,-30),(42,-18),(129,-117),(14,-107),(-67,-134),(-111,-92)], BLUE)
    polygon([(-28,-30),(-11,-84),(-67,-134),(-111,-92)], RED)
    polygon([(42,-18),(129,-117),(49,-93),(20,-51)], "#e0a143")
    polygon([(-13,-98),(13,-103),(8,-149),(-11,-165),(-32,-162),(-20,-141)], DARK)
    polygon([(45,-96),(59,-93),(86,-149),(105,-161),(76,-165),(55,-138)], "#4b465b")
    # Маска, асиметричний головний убір і геометричні деталі.
    polygon([(-27,106),(-22,143),(10,159),(40,139),(33,107),(10,89)], "#dfa783")
    polygon([(-47,148),(7,200),(66,168),(40,139),(1,159)], RED)
    polygon([(7,200),(24,175),(66,168)], YELLOW)
    line([(-13,127),(0,131),(14,127),(24,131)], DARK, 3)
    line([(5,126),(1,116),(9,115)], "#a86468", 2)
    for x,y in [(-4,36),(9,26),(22,16)]:
        dot(x,y,3,"#f7edcf")
    for x,y in [(-143,-22),(145,-17),(-131,157),(140,167)]:
        line([(x-6,y),(x+6,y)], DARK, 2)
        line([(x,y-6),(x,y+6)], DARK, 2)

draw_scene()
screen.update()
turtle.done()
