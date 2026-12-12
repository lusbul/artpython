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

# Петриківський розпис
def flower(x,y,r):
    for i in range(12):
        a=i*30; t=radians(a)
        ellipse(x+r*.65*cos(t),y+r*.65*sin(t),r*.64,r*.19,'#ffcf67',a,'#df4651')
    dot(x,y,r*.28,'#f5cb4d')
line([(-175,-155),(-80,-90),(0,5),(100,110)],'#66c47c',5)
for x,y,a in [(-110,-105,145),(-55,-60,-25),(35,45,140),(85,85,10)]: ellipse(x,y,60,17,'#a7e58e',a,'#318f6c')
flower(-100,55,62); flower(82,110,70); flower(105,-80,55)
for i in range(12): dot(-155+i*9,-150+18*sin(i),6,'#e94e59')

screen.update()
turtle.done()
