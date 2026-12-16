import turtle

screen = turtle.Screen()
screen.setup(520, 520)
screen.bgcolor("#10243a")
pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)
screen.tracer(0)

from math import sin, cos, pi, sqrt, radians
import random
random.seed(24)

def line(points, color="#f7c948", width=2, fill=None):
    pen.penup(); pen.goto(*points[0]); pen.pencolor(color); pen.pensize(width)
    if fill: pen.fillcolor(fill); pen.begin_fill()
    pen.pendown()
    for p in points[1:]: pen.goto(*p)
    if fill: pen.goto(*points[0]); pen.end_fill()
    pen.penup()

def dot(x,y,r,color):
    pen.penup(); pen.goto(x,y); pen.dot(2*r,color)

def ellipse(x,y,a,b,color,angle=0,fill=None,width=2):
    t=radians(angle)
    pts=[(x+a*cos(i*pi/30)*cos(t)-b*sin(i*pi/30)*sin(t),y+a*cos(i*pi/30)*sin(t)+b*sin(i*pi/30)*cos(t)) for i in range(61)]
    line(pts,color,width,fill)

def poly(x,y,r,n,color,angle=0,fill=None,width=2):
    pts=[(x+r*cos(radians(angle)+i*2*pi/n),y+r*sin(radians(angle)+i*2*pi/n)) for i in range(n+1)]
    line(pts,color,width,fill)

def rect(x,y,w,h,color):
    line([(x,y),(x+w,y),(x+w,y+h),(x,y+h),(x,y)],color,1,color)

# Червона калина. Гроно будується гілочками та ягодами різного розміру.
MAIN_BRANCH = (42, 142)
SEED = 23
random.seed(SEED)
rng = random

def leaf(x, y, scene_angle, scene_color):
    # П'ять лопатей і зубчастий край у локальних координатах.
    contour = [(0,0),(-30,24),(-57,43),(-46,48),(-66,72),(-42,63),
              (-49,90),(-23,76),(-11,119),(0,134),(15,109),(14,83),
              (36,96),(32,71),(57,80),(43,57),(64,52),(39,33),(20,20)]
    a = radians(scene_angle)
    def berry_point(t):
        u,v=t
        return (x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a))
    line([berry_point(t) for t in contour], "#2e5d44", 2, scene_color)
    line([berry_point((0,0)),berry_point((0,113))], "#86a562", 2)
    for to in [(-47,74),(-49,49),(47,66),(44,49)]:
        line([berry_point((0,26)),berry_point(to)], "#76915e", 1)

line([(155,219),(116,193),(67,159),(16,131),(-43,102)],"#8d6544",12)
line([(156,222),(116,196),(66,162),(15,134),(-44,105)],"#bb8d5c",2)
leaf(-41,103,51,"#4f7a50")
leaf(68,155,-63,"#47724a")
leaf(-25,109,-50,"#395e3e")

# Від центральної гілки тягнуться тонкі плодоніжки.
clusters=[(-110,-10),(-52,-57),(8,-81),(68,-60),(116,-23)]
berries=[]
for x,y in clusters:
    line([MAIN_BRANCH, (int(.45*x+13),y+60), (x,y+24)],"#a18763",2)
    for _ in range(8):
        bx=x+rng.randint(-33,33);by=y+rng.randint(-50,14)
        line([(x,y+20),(bx,by+5)],"#8f7760",1)
        berries.append((bx,by,rng.randint(11,19)))
for x,y,r in sorted(berries,key=lambda t:-t[1]):
    dot(x+2,y-2,r,"#6f172b")
    dot(x,y,r*.86,"#b72d43")
    dot(x-2,y+3,r*.65,"#d84955")
    dot(x-r*.29,y+r*.31,r*.15,"#f78b81")

screen.update()
turtle.done()
