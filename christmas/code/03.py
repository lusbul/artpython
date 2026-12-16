import turtle
from math import sin, cos, pi, radians, sqrt
import random

screen = turtle.Screen()
screen.setup(560, 560)
screen.title('Дідух')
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

# Дідух: колоски збираються в урочистий різдвяний сніп.
# Збільшіть КІЛЬКІСТЬ або змініть розкид верхівок.
COUNT = 5

def draw_scene():
    random.seed(33)
    rng = random
    from math import atan2, degrees
    light, dark = "#f7cb77", "#ad6c3f"

    for x,y,r in [(-194,116,11),(-139,192,8),(-173,-45,15),(182,133,18),
                  (157,202,9),(206,-76,13),(111,-130,9),(-146,-143,9)]:
        dot(x,y,r,"#1e3948")
        dot(x,y,r*.48,"#274653")
    ellipse(0,-192,168,25,"#0a1a2b",0,"#0a1a2b",1)
    line([(-143,-189),(-65,-184),(62,-185),(157,-190)],"#26364a",2)

    def wheat_ear(x,y,base_x,base_y,lean,highlight):
        scene_angle = radians(lean)
        dx,dy = sin(scene_angle),cos(scene_angle)
        nx,ny = dy,-dx
        line([(base_x,base_y),(base_x*.35+x*.65,y-63),(x,y)],
             highlight,2.5)
        line([(x-8*dx,y-8*dy),(x+49*dx,y+49*dy)],light,2)
        for i in range(7):
            across = 1 - abs(i-2.8)*.12
            for side in [-1,1]:
                a,c = x+dx*(i*7)+nx*side*5, y+dy*(i*7)+ny*side*5
                along = degrees(atan2(dy,dx))+side*29
                ellipse(a,c,8*across,3.2*across,
                        "#805132",along,highlight,1)
                line([(a+dx*2,c+dy*2),(a+dx*11+side*nx*4,c+dy*11+side*ny*4)],
                     light,1)

    # Три групи стебел: спочатку бічні, потім вища центральна.
    for offset, height, direction in [(-76,111,-26),(76,117,26),(0,151,0)]:
        for i in range(COUNT):
            x = offset+(i-(COUNT-1)/2)*13+rng.randint(-4,4)
            y = height+rng.randint(-12,10)-abs(x-offset)//2
            wheat_ear(x,y,offset*.39+rng.randint(-14,14),-173+rng.randint(-8,8),
                  direction+rng.randint(-7,7),rng.choice(["#b9874e","#dab06a","#efbe70"]))

    # Стрічка закриває місце перев'язування. Кінці звисають спереду.
    line([(-27,-54),(-73,-36),(-84,-52),(-74,-75),(-51,-67),(-27,-54)],
         "#c45153",2,"#a7334a")
    line([(24,-55),(66,-39),(83,-50),(72,-72),(51,-69),(24,-55)],
         "#c45153",2,"#a7334a")
    line([(-27,-57),(-45,-96),(-52,-133),(-35,-121),(-21,-139),(-24,-97),
          (-8,-65)],"#d66764",2,"#b64854")
    line([(10,-61),(23,-105),(22,-138),(33,-122),(50,-136),(42,-99),
          (29,-60)],"#d66764",2,"#b64854")
    ellipse(0,-60,31,11,"#f0a776",0,"#be4d50",2)
    line([(-28,-60),(0,-58),(27,-61)],"#ed9b71",1)

draw_scene()
screen.update()
turtle.done()
