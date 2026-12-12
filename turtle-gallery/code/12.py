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

# Міст. Трикутна ферма повторюється над річкою.
КІЛЬКІСТЬ_ПРОЛЬОТІВ = 8
ПОСІВ = 12
випадок = random.Random(ПОСІВ)

def відтінок(a,b,t):
    return "#"+"".join(f"{round(u+(v-u)*t):02x}" for u,v in zip(a,b))

# Шари неба та річки. На горизонті — низький далекий берег.
for i in range(28):
    rect(-260, -84 + i*12.3, 520, 12.5,
         відтінок((239,193,147),(64,104,148),i/27))
for i in range(19):
    rect(-260, -260 + i*9.4, 520, 9.6,
         відтінок((26,72,94),(116,132,144),i/18))
край=[(x,-80+8*sin(x/75)+3*sin(x/10)) for x in range(-260,261,5)]
line(край+[(260,-103),(-260,-103)],"#536670",2,"#536670")
dot(-153,109,29,"#ffdf9d")
for _ in range(110):
    x=випадок.randint(-250,245)
    y=випадок.randint(-254,-107)
    довжина=випадок.randint(4,25)
    тон=випадок.choice(["#5b91a4","#749da8","#9da6a4","#3e748b"])
    line([(x,y),(x+довжина,y+1)],тон,1)

# Теплі відблиски від мосту на воді.
for x in (-179,-63,65,183):
    for i in range(10):
        y=-125-i*11
        m=x+випадок.randint(-8,8)
        w=випадок.randint(3,14)+i
        line([(m-w,y),(m+w,y)],"#b89b77" if i<4 else "#779399",2)

# Опори: різні тони передньої та бічної граней додають об'єму.
for x in (-181,-62,62,178):
    line([(x-12,-8),(x+10,-8),(x+12,-111),(x-14,-111)],
         "#6c655e",2,"#9b8a7b")
    line([(x+10,-8),(x+19,-4),(x+19,-105),(x+12,-111)],
         "#625a58",1,"#655b57")
    line([(x-17,-27),(x+23,-27)],"#524a48",3)
    line([(x-7,-39),(x-8,-108)],"#b4a090",2)

ЛІВО = -240
ПРАВО = 240
НИЗ = -12
ВЕРХ = 69
крок = (ПРАВО-ЛІВО)/КІЛЬКІСТЬ_ПРОЛЬОТІВ

# Дальня ферма дещо зміщена вбік, тож видно ширину полотна.
for dx,dy,темний,світлий in [(9,11,"#6b584c","#9a7960"),(0,0,"#524e53","#ebbf7c")]:
    for y in (НИЗ,ВЕРХ):
        line([(ЛІВО+dx,y+dy),(ПРАВО+dx,y+dy)],темний,8 if dx==0 else 5)
        line([(ЛІВО+dx,y+dy+2),(ПРАВО+dx,y+dy+2)],світлий,2)
    for i in range(КІЛЬКІСТЬ_ПРОЛЬОТІВ):
        x=ЛІВО+i*крок+dx
        a,b,c=(x,НИЗ+dy),(x+крок/2,ВЕРХ+dy),(x+крок,НИЗ+dy)
        line([a,b,c],темний,7 if dx==0 else 4)
        line([(a[0],a[1]+2),(b[0],b[1]+2),(c[0],c[1]+2)],світлий,2)
        if dx==0:
            for vx,vy in (a,b):
                dot(vx,vy,3,"#e9bf86")

line([(ЛІВО,-19),(ПРАВО,-19),(ПРАВО+9,-9),(ЛІВО+9,-9)],"#524a46",2,"#66564d")
line([(ЛІВО,-10),(ПРАВО,-10)],"#cfac78",3)

screen.update()
turtle.done()
