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

# Пшеничне поле. Віддалене малюємо дрібніше, ближнє — детальніше.
ПОСІВ = 24
КІЛЬКІСТЬ_КОЛОСКІВ = 26
випадок = random.Random(ПОСІВ)
for смуга in range(34):
    t=смуга/33
    rgb=[int(a+(b-a)*t) for a,b in zip((245,192,117),(67,108,149))]
    rect(-260,-52+смуга*9.2,520,9.3,"#"+"".join(f"{c:02x}" for c in rgb))
dot(120,81,39,"#ffe4aa")
for y,колір,хвиля in [(-16,"#b78952",13),(-43,"#be8b46",23),(-75,"#946636",27)]:
    верх=[(x,y+хвиля*sin(x/128+y/41)) for x in range(-260,261,10)]
    line(верх+[(260,-260),(-260,-260)],колір,1,колір)
for _ in range(150):
    x=випадок.randint(-259,259); y=випадок.randint(-255,-36)
    тон=випадок.choice(["#ad7b3d","#ca994c","#855b32","#dbae65"])
    line([(x,y),(x+випадок.randint(4,19),y+випадок.randint(0,3))],тон,1)

def колосок(x, y, s, нахил):
    # s — масштаб. У кожному ярусі зернини ростуть вліво і вправо.
    h=135*s
    верхівка=(x+нахил,y+h)
    line([(x,y),(x+нахил*.22,y+h*.55),верхівка],"#a66f30",max(1,4*s))
    line([(x-1,y),(x+нахил*.22-1,y+h*.55),(верхівка[0]-1,верхівка[1])],"#e8b856",max(1,2*s))
    for i in range(7):
        cx=верхівка[0]+i*нахил*.027; cy=верхівка[1]+i*8*s
        ширина=8*s*(1-i/9)
        for бік in (-1,1):
            gx=cx+бік*ширина
            ellipse(gx,cy,5*s,10*s,"#bb8034",бік*34,"#efd078",1)
            ellipse(gx-бік*s,cy+2*s,2*s,6*s,"#f9e2a0",бік*34,None,1)
            line([(gx+бік*2*s,cy+4*s),(gx+бік*11*s,cy+20*s)],"#e4ad55",1)
    line([(верхівка[0],верхівка[1]+46*s),(верхівка[0]+5*s,верхівка[1]+72*s)],"#f0cc78",1)

for i in range(КІЛЬКІСТЬ_КОЛОСКІВ):
    передній=i/КІЛЬКІСТЬ_КОЛОСКІВ
    x=випадок.randint(-252,252)
    y=-110-177*передній
    s=.28+передній*.87+випадок.uniform(-.07,.09)
    колосок(x,y,s,випадок.randint(-18,25)*s)

screen.update()
turtle.done()
