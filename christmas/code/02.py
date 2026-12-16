import turtle
from math import sin, cos, pi, radians, sqrt
import random

screen = turtle.Screen()
screen.setup(560, 560)
screen.title('Ялинка з іграшками')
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

# Ялинка з іграшками: підберіть власну палітру до ялинкових кульок.
ORNAMENT_COLORS = [(-25,115,"#cc4158"),(37,77,"#e6aa58"),(-55,39,"#4fadc4"),
           (8,18,"#dc6676"),(66,-29,"#4fadc4"),(-93,-40,"#e6aa58"),
           (-30,-52,"#cc4158"),(48,-94,"#e6aa58"),
           (-111,-105,"#4fadc4"),(116,-104,"#cc4158")]
   
def draw_scene():
    random.seed(27)
    rng = random
    for _ in range(53):  # Сніг, який не закриває прикрас.
        x, y = rng.randint(-250,250), rng.randint(-180,252)
        if abs(x) > 113 - .34*y:
            dot(x,y,rng.choice([1,1.5,2.3]),rng.choice(["#759ba7","#b1c8c9","#dfebdf"]))
    ellipse(0,-176,210,26,"#8bb4bf",0,"#9ec5ca",1)
    ellipse(0,-166,177,19,"#d8e9e2",0,"#d8e9e2",1)
    rect(-19,-162,38,80,"#684b44")
    rect(-16,-160,11,75,"#947056")

    def branches(y,w,h,shade,shadow):
        edge = [(-w,y),(-w*.78,y+11),(-w*.82,y-4),(-w*.51,y+8),
                (-w*.55,y-10),(-w*.25,y+3),(-w*.25,y-14),(0,y-3),
                (w*.26,y-14),(w*.24,y+2),(w*.53,y-10),(w*.49,y+6),
                (w*.82,y-5),(w*.78,y+9),(w,y)]
        line([(0,y+h),*edge],shade,2,shade)
        line([(0,y+h),*edge[7:]],shadow,1,shadow)
        line([(-w*.69,y+14),(-w*.39,y+14),(-w*.42,y+10),
              (-w*.16,y+13),(0,y+10)], "#79a799",2)

    for y,w,h,shade,shadow in [(-130,162,173,"#326b62","#255747"),
        (-82,132,163,"#3f7b6b","#2c6556"),(-28,104,151,"#458273","#326d62"),
        (23,79,133,"#539285","#407f75"),(70,55,121,"#609c87","#468474")]:
        branches(y,w,h,shade,shadow)

    # Послідовність точок дає провисання гірлянди, як у намиста.
    for y, scene_width in [(102,39),(52,65),(-3,84),(-53,112),(-99,137)]:
        scene_points = [(j*scene_width/12, y-15*cos(j*pi/24)-j*.43) for j in range(-12,13)]
        line(scene_points,"#b78a51",2)
        for x,py in scene_points[::2]: dot(x,py,2,"#f0d28a")

    for x,y,shade in ORNAMENT_COLORS:
        line([(x,y+11),(x-1,y+18)],"#dfc095",1)
        rect(x-4,y+9,8,5,"#e2b369")
        dot(x,y,12,"#3c4850")
        dot(x-1,y+1,10,shade)
        ellipse(x-4,y+5,4,2,"#ffe1bc",35,"#ffe1bc",1)

    tip = [(r*cos(pi/2+i*pi/5),196+r*sin(pi/2+i*pi/5))
               for i in range(10) for r in [23 if i%2==0 else 9]]
    line(tip,"#ffe0a0",2,"#eab050")
    dot(0,196,4,"#ffffc9")

draw_scene()
screen.update()
turtle.done()
