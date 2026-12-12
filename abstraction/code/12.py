import turtle
from math import sin, cos, pi, radians, sqrt
import random

screen = turtle.Screen()
screen.setup(560, 560)
screen.title('Тканина з кольорових дуг')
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

def draw_scene():
    # Змінюйте ЗСУВ на 1 або 2: мотив залишиться, а ритм кольорів зміниться.
    OFFSET = 0
    STEP = 96
    palette = ["#294565", "#e5a337", "#ad3442", "#4f8c81", "#eddbb9"]
    backdrop = "#f4ede1"

    def quarter(x, y, r, start, scene_color):
        vertices = [radians(start+90*i/20) for i in range(21)]
        arc = [(x+r*cos(t), y+r*sin(t)) for t in vertices]
        line([(x,y)]+arc, scene_color, 1, scene_color)

    for row in range(4):
        for column in range(4):
            x, y = -2*STEP+column*STEP, -2*STEP+row*STEP
            rect(x, y, STEP, STEP, palette[(row+2*column+OFFSET)%5])
            # Поворот мотиву на 90° змінює кут, із якого виростає дуга.
            scene_angle = (row+column+2*row*column)%4
            ox, oy = [(0,0),(STEP,0),(STEP,STEP),(0,STEP)][scene_angle]
            for i, r in enumerate([.96,.71,.46,.21]):
                scene_color = palette[(2*row+column+i+1+OFFSET)%5]
                quarter(x+ox,y+oy,STEP*r,90*scene_angle,scene_color)

    # Вузька світла рамка відокремлює орнамент від фону.
    b = 2*STEP+4
    line([(-b,-b),(b,-b),(b,b),(-b,b),(-b,-b)],backdrop,7)

draw_scene()
screen.update()
turtle.done()
