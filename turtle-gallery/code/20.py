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

# Годинниковий механізм
def gear(x,y,r,n):
    pts=[]
    for i in range(n*4+1):
        a=i*2*pi/(n*4);q=r if i%4 in [1,2] else r*.83
        pts.append((x+q*cos(a),y+q*sin(a)))
    line(pts,'#f5d27b',3,'#8f713c')
    ellipse(x,y,r*.53,r*.53,'#f5d27b',fill='#162b45')
    for i in range(6):
        a=i*pi/3;line([(x,y),(x+r*.48*cos(a),y+r*.48*sin(a))],'#f5d27b',5)
    dot(x,y,9,'#f5d27b')
gear(-75,25,110,18);gear(96,25,70,12);gear(65,-115,65,10)

screen.update()
turtle.done()
