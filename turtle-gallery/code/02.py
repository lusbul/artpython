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

# Червоний мак. Кожна пелюстка має вигнутий край і власний відтінок.
ROTATION = -13
SEED = 12
random.seed(SEED)
rng = random

def curve(a, b, c, d, n=18):
    return [tuple((1-t)**3*a[k] + 3*t*(1-t)**2*b[k]
                  + 3*t*t*(1-t)*c[k] + t**3*d[k] for k in (0,1))
            for t in (i/n for i in range(n+1))]

# Фон: розмиті зелені плями, як у саду поза фокусом.
for r, shade in [(249, "#14333b"), (202, "#1b4243"), (153, "#224a48")]:
    dot(-7, 35, r, shade)
for _ in range(35):
    x, y = rng.randint(-238,238), rng.randint(-238,238)
    dot(x,y,rng.randint(4,22),rng.choice(["#28514a","#214741","#33584a"]))

# Стебло і два листки, частково сховані за квіткою.
line(curve((-39,-249),(-55,-174),(-2,-97),(4,25)), "#456345", 12)
line(curve((-42,-249),(-58,-174),(-5,-97),(1,25)), "#7c945d", 3)
line([(-41,-210),(-79,-207),(-101,-185),(-124,-182),(-165,-147),
      (-109,-152),(-85,-163),(-71,-175),(-40,-207)],"#5d805b",2,"#426748")
line([(-42,-207),(-101,-171),(-154,-151)],"#789a61",1)
line([(-21,-169),(12,-150),(34,-150),(52,-129),(93,-117),
      (64,-154),(37,-174),(13,-179),(-21,-167)],"#5d805b",2,"#466e4d")
line([(-18,-169),(28,-159),(78,-129)],"#789a61",1)

def petal(scene_angle, s, outer, middle, base):
    # Перетворюємо локальні точки пелюстки на точки всього малюнка.
    a=radians(scene_angle+ROTATION)
    def xy(p):
        x,y=p
        return (s*(x*cos(a)-y*sin(a)), 37+s*(x*sin(a)+y*cos(a)))
    edge=curve((0,0),(-65,9),(-113,89),(-104,120))
    edge+=curve((-104,120),(-97,155),(-47,172),(-26,151))[1:]
    edge+=curve((-26,151),(4,176),(72,174),(103,126))[1:]
    edge+=curve((103,126),(115,85),(55,22),(0,0))[1:]
    line([xy(p) for p in edge],outer,2,outer)
    spot=curve((0,8),(-56,32),(-96,104),(-80,129))
    spot+=curve((-80,129),(-30,151),(34,153),(80,120))[1:]
    spot+=curve((80,120),(83,83),(42,34),(0,8))[1:]
    line([xy(p) for p in spot],middle,1,middle)
    shadow=curve((0,2),(-32,14),(-49,49),(-50,75))
    shadow+=curve((-50,75),(-21,56),(24,61),(51,81))[1:]
    shadow+=curve((51,81),(37,48),(20,24),(0,2))[1:]
    line([xy(p) for p in shadow],base,1,base)
    for x in [-73,-49,-21,24,49,75]:
        vein=curve((x*.18,16),(x*.30,52),(x*.89,98),(x,127))
        line([xy(p) for p in vein],outer,1)

for scene_angle,s,from_point,center_color,outline_color in [
    (138,1.02,"#a9243c","#ce3546","#711b35"),
    (42,.99,"#b6273d","#e2414c","#7a1c35"),
    (-53,.98,"#cb2c43","#f05357","#8b2239"),
    (-140,1.03,"#da3448","#ed5258","#982539"),
]:
    petal(scene_angle,s,from_point,center_color,outline_color)

# Навколо зеленої коробочки — кільце тичинок.
dot(0,37,37,"#451c31")
for i in range(42):
    a=i*2*pi/42
    r=rng.uniform(28,43)
    line([(20*cos(a),37+20*sin(a)),(r*cos(a),37+r*sin(a))],"#49283c",1)
    dot(r*cos(a),37+r*sin(a),3.4,rng.choice(["#252737","#3c3045","#65506c"]))
dot(0,37,21,"#5e6a47")
dot(-2,40,17,"#77865b")
for i in range(10):
    a=i*2*pi/10
    line([(-2,40),(-2+15*cos(a),40+15*sin(a))],"#47503a",1)

screen.update()
turtle.done()
