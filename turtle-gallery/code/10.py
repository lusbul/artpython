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

# Куполи Софії Київської
def tower(x,y,w,h):
    rect(x-w/2,y,w,h,'#e7d8b3')
    line([(x-w/2,y+h),(x-w*.55,y+h+22),(x-w*.3,y+h+48),(x,y+h+70),(x+w*.3,y+h+48),(x+w*.55,y+h+22),(x+w/2,y+h)],'#f5d36b',3,'#b69b3c')
    line([(x,y+h+70),(x,y+h+98)],'#f5d36b',3)
    line([(x-10,y+h+88),(x+10,y+h+88)],'#f5d36b',3)
    for a in [-.24,.24]: rect(x+a*w-5,y+15,10,35,'#466778')
rect(-210,-160,420,65,'#b7aa85')
for x in [-150,150,-75,75,0]: tower(x,-95,62 if x else 85,95 if x else 160)

screen.update()
turtle.done()
