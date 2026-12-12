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

# Український вітряк
line([(-78,-170),(-50,40),(50,40),(78,-170),(-78,-170)],'#e7c99c',3,'#96734e')
poly(0,65,76,3,'#e7c99c',90,'#674c39')
for i in range(4):
    a=radians(i*90+25); c=cos(a); s=sin(a)
    def p(x,y): return (x*c-y*s,55+x*s+y*c)
    line([p(15,-6),p(175,-6),p(175,28),p(55,28),p(15,-6)],'#f4d7a4',3,'#b98a50')
    for j in range(60,175,18): line([p(j,-6),p(j,28)],'#654a38',2)
dot(0,55,13,'#f6d477')

screen.update()
turtle.done()
