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

# Софія Київська: стилізований силует, не точне креслення.
# Грушоподібні бані й вибілені фасади нагадують про українське бароко.
white, shadow, cornice = "#f3ead8", "#c6c5b6", "#adac9e"
gold = ("#805212", "#cf9a34", "#f4cb5f", "#ffe6a0")
green = ("#264b41", "#467360", "#68946e", "#add09c")

def polygon(scene_points, scene_color):
    line(scene_points, scene_color, 1, scene_color)

# Небо, далекі дерева і бруківка створюють простір, але не приховують фасад.
for i in range(24):
    tint = "#" + "".join(f"{round(a+(b-a)*i/23):02x}"
                            for a, b in zip((185, 202, 204), (41, 76, 111)))
    rect(-260, -130 + i*17, 520, 17, tint)
for x, y, length in [(-224, 150, 112), (75, 175, 125), (-258, 65, 82), (135, 95, 100)]:
    line([(x, y), (x+length*.48, y+3), (x+length, y+1)], "#bccdcf", 2)
for x, y, r, shade in [(-227,-124,34,"#6c8d7f"), (227,-127,44,"#6c8d7f"),
                      (-245,-143,45,"#526e64"), (237,-145,35,"#54786a")]:
    dot(x, y, r, shade)
rect(-260, -260, 520, 115, "#aab2ab")

def arch(x, y, scene_width, height, scene_color):
    a = scene_width / 2
    c = y + height - a
    arc = [(x+a*cos(i*pi/18), c+a*sin(i*pi/18)) for i in range(19)]
    polygon([(x-a, y), (x+a, y), *arc], scene_color)

def window(x, y, w, h):
    arch(x, y-3, w+8, h+8, "#ada895")
    arch(x, y, w, h, "#42505a")
    line([(x,y+1),(x,y+h-4)], "#827f70", 1)
    line([(x-w/2,y+h*.45),(x+w/2,y+h*.45)], "#827f70", 1)

def pediment(x, y, scene_width, rise, shade):
    # Дві симетричні половини з плавним підйомом до середини.
    edge = [(x+i*scene_width/40, y+rise*cos(i*pi/40)**2)
            for i in range(-20,21)]
    polygon([(x-scene_width/2,y-9), *edge, (x+scene_width/2,y-9)], shade)
    line(edge, "#e2dac4", 3)

def cross(x, y, s):
    line([(x,y),(x,y+22*s)], "#a97125", max(2, 3*s))
    line([(x-6*s,y+14*s),(x+6*s,y+14*s)], "#e8b955", max(2, 3*s))
    dot(x, y+22*s, max(1, 2*s), "#efc36b")

def dome(x, y, s, palette):
    """Одна баня: барабан, грушоподібний силует, ребра та хрест."""
    dark, base, light, glint = palette
    rect(x-26*s, y-11*s, 52*s, 42*s, shadow)
    rect(x-24*s, y-9*s, 32*s, 40*s, white)
    for dx in (-13, 0, 13):
        arch(x+dx*s, y-3*s, 7*s, 25*s, "#566065")
    rect(x-28*s,y+27*s,56*s,6*s,cornice)
    y += 31*s
    # Пара «ширина, висота» задає профіль. Боки віддзеркалені.
    profile = [(29,0),(32,8),(30,17),(25,25),(18,32),(12,40),(8,46),(6,54)]
    def side(direction, scale):
        return [(x+direction*w*s*scale, y+h*s) for w,h in profile]
    polygon(side(-1,1)+side(1,1)[::-1], dark)
    polygon(side(-1,.96)+side(1,.55)[::-1], base)
    polygon(side(-1,.57)+side(1,.06)[::-1], light)
    line(side(-1,.27), glint, max(1,2*s))
    line([(x-29*s,y),(x+29*s,y)], dark, max(1,3*s))
    rect(x-6*s,y+52*s,12*s,8*s,base)
    cross(x, y+60*s, s)

# Покрівлі задніх ярусів з'єднують бані з основним корпусом.
polygon([(-153,-42),(-153,0),(-114,11),(-108,29),(-85,39),
          (-81,66),(-38,66),(-20,83),(20,83),(38,66),(81,66),
          (85,39),(108,29),(114,11),(153,0),(153,-42)], "#637e71")
polygon([(-108,-41),(-108,25),(-76,56),(-35,56),(-20,70),(20,70),
          (35,56),(76,56),(108,25),(108,-41)], "#ded8c5")
line([(-108,26),(-76,57),(-35,57),(-20,72),(20,72),
      (35,57),(76,57),(108,26)], "#939e86", 2)

# Дальні бані малюються першими; ближні частково перекриють їх.
for x, y, s in [(-166,-43,.57),(-124,14,.69),(-72,72,.67),
                (72,72,.67),(124,14,.69),(166,-43,.57)]:
    dome(x,y,s,green)
dome(0,77,1.32,gold)

# Білі галереї з двома ярусами й бароковими фронтонами.
rect(-177,-144,354,117,shadow)
rect(-172,-136,344,105,white)
rect(-176,-91,352,5,cornice)
rect(-176,-35,352,4,cornice)
for x in (-145,-110,-75,75,110,145):
    window(x,-128,15,28)
    window(x,-80,17,30)
for x in (-180,-126,126,171):
    rect(x,-143,9,112,"#ded6c0")
    rect(x-2,-148,13,7,"#aea993")

pediment(-117,-32,102,36,white)
pediment(117,-32,102,36,white)
dome(-116,-23,.82,green)
dome(116,-23,.82,green)
rect(-65,-146,130,153,shadow)
rect(-60,-140,118,143,white)
pediment(0,2,130,36,white)
for x in (-58,50):
    rect(x,-142,9,145,"#ded6c0")
    rect(x-2,-146,13,6,cornice)
for x in (-35,0,35):
    window(x,-57,15,33)
rect(-64,-72,128,5,cornice)
arch(0,-142,44,57,"#aa9b80")
arch(0,-142,33,48,"#514739")
line([(0,-140),(0,-98)], "#928165",2)
for i in range(4):
    rect(-40-i*3,-146-i*4,80+6*i,3,"#817b6d")
for x in range(-210,211,35):
    line([(x,-260),(x*.41,-163)], "#8a928e", 1)
for y in (-176,-191,-213,-242):
    line([(-260,y),(260,y)], "#8a928e", 1)

screen.update()
turtle.done()
