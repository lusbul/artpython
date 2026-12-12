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

# Голуб миру
for side in [-1,1]:
    for i in range(7): ellipse(side*(75+i*13),25+i*12,75,13,'#c8e6f4',side*(45+i*3),'#e8f4fa')
ellipse(0,-20,41,83,'#e8f4fa',-15,'#e8f4fa')
dot(17,65,31,'#e8f4fa');dot(29,73,4,'#15283d')
line([(43,65),(68,57),(43,52)],'#efc653',2,'#efc653')
line([(62,57),(115,23)],'#71b884',3)
for i in range(4): ellipse(72+i*10,52-i*7,12,5,'#71b884',35,'#71b884')

screen.update()
turtle.done()
