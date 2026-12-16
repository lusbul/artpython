import turtle
from math import sin, cos, pi, radians, sqrt
import random

screen = turtle.Screen()
screen.setup(560, 560)
screen.title('Різдвяна зірка')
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

# Різдвяна зірка: зміни розмах променів або колір стрічок.
RAY_COUNT = 8
SWING = 175
COLORS = ["#bf2f43", "#d93351", "#827132", "#bf2f43",
           "#d93351", "#827132", "#bf2f43", "#d93351"]

def draw_scene():
    cx, cy = 0, 56
    gold, highlight = "#efb753", "#ffe0a1"

    def scene_point(r, scene_angle):
        return cx + r*cos(scene_angle), cy + r*sin(scene_angle)

    # Зірку колядників тримає дерев'яна жердина.
    line([(7, 53), (7, -220)], "#613f39", 17)
    line([(3, 46), (3, -218)], "#c69061", 4)
    for i, (x, scene_color) in enumerate([(-85,"#c34058"),(-38,"#e8ad54"),
                                    (42,"#4287a0"),(80,"#c34058")]):
        end = -174 - (i % 2)*37
        edge = [(x + 9*sin(j/6+i), -26+j*(end+26)/30) for j in range(31)]
        line(edge, scene_color, 9)
        line([(a-1,b) for a,b in edge], "#f2c982", 1)

    for i in range(RAY_COUNT):
        scene_angle = pi/2 + 2*pi*i/RAY_COUNT
        tip = scene_point(SWING, scene_angle)
        left = scene_point(77, scene_angle-pi/RAY_COUNT)
        right = scene_point(77, scene_angle+pi/RAY_COUNT)
        line([left, tip, right, (cx,cy)], gold, 3, COLORS[i%len(COLORS)])
        line([(cx,cy), tip, right], "#9a3b4e", 1, "#9a3b4e")
        line([(cx,cy), tip], gold, 2)
        line([left, tip, right], gold, 3)
        for r in (99, 120, 140):
            x, y = scene_point(r, scene_angle)
            dot(x, y, 2.4 if r != 120 else 3.6, highlight)

    for r, shade in [(72, "#9f3545"), (66, gold), (60,"#214663"), (49,"#24536d")]:
        dot(cx, cy, r, shade)
    for i in range(12):
        angle_rad = i*pi/6
        x, y = scene_point(51, angle_rad); dot(x,y,2.5,highlight)
        x, y = scene_point(21, angle_rad); ellipse(x,y,14,4,gold,i*30,gold,1)
    dot(cx,cy,11,"#a52b42")
    dot(cx,cy,6,highlight)

    for x,y in [(-217,122),(-203,35),(-185,201),(197,193),(218,123),
                (205,10),(-196,-97),(192,-131),(-125,-196),(124,-215)]:
        line([(x-5,y),(x+5,y)],"#e6b967",1)
        line([(x,y-5),(x,y+5)],"#e6b967",1)

draw_scene()
screen.update()
turtle.done()
