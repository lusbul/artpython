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
SEED = 24
WHEAT_EAR_COUNT = 26
random.seed(SEED)
rng = random
for band in range(34):
    t=band/33
    rgb=[int(a+(b-a)*t) for a,b in zip((245,192,117),(67,108,149))]
    rect(-260,-52+band*9.2,520,9.3,"#"+"".join(f"{c:02x}" for c in rgb))
dot(120,81,39,"#ffe4aa")
for y,scene_color,wave in [(-16,"#b78952",13),(-43,"#be8b46",23),(-75,"#946636",27)]:
    top=[(x,y+wave*sin(x/128+y/41)) for x in range(-260,261,10)]
    line(top+[(260,-260),(-260,-260)],scene_color,1,scene_color)
for _ in range(150):
    x=rng.randint(-259,259); y=rng.randint(-255,-36)
    shade=rng.choice(["#ad7b3d","#ca994c","#855b32","#dbae65"])
    line([(x,y),(x+rng.randint(4,19),y+rng.randint(0,3))],shade,1)

def draw_wheat_ear(x, y, s, lean):
    # s — масштаб. У кожному ярусі зернини ростуть вліво і вправо.
    h=135*s
    peak=(x+lean,y+h)
    line([(x,y),(x+lean*.22,y+h*.55),peak],"#a66f30",max(1,4*s))
    line([(x-1,y),(x+lean*.22-1,y+h*.55),(peak[0]-1,peak[1])],"#e8b856",max(1,2*s))
    for i in range(7):
        cx=peak[0]+i*lean*.027; cy=peak[1]+i*8*s
        scene_width=8*s*(1-i/9)
        for side in (-1,1):
            gx=cx+side*scene_width
            ellipse(gx,cy,5*s,10*s,"#bb8034",side*34,"#efd078",1)
            ellipse(gx-side*s,cy+2*s,2*s,6*s,"#f9e2a0",side*34,None,1)
            line([(gx+side*2*s,cy+4*s),(gx+side*11*s,cy+20*s)],"#e4ad55",1)
    line([(peak[0],peak[1]+46*s),(peak[0]+5*s,peak[1]+72*s)],"#f0cc78",1)

for i in range(WHEAT_EAR_COUNT):
    front=i/WHEAT_EAR_COUNT
    x=rng.randint(-252,252)
    y=-110-177*front
    s=.28+front*.87+rng.uniform(-.07,.09)
    draw_wheat_ear(x,y,s,rng.randint(-18,25)*s)

screen.update()
turtle.done()
