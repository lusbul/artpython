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

# Терикони Донбасу. Умовний пейзаж, а не карта реального місця.
def scene_color(start_x, end_x, fraction):
    return "#" + "".join(f"{round(start_x[i] + (end_x[i] - start_x[i]) * fraction):02x}"
                         for i in range(3))

# Теплий обрій поступово переходить у синє небо.
for band in range(32):
    tint = scene_color((239, 179, 131), (42, 72, 109), band / 31)
    rect(-260, -60 + band * 10, 520, 10, tint)

dot(-141, 69, 31, "#eaba87")
dot(-141, 69, 25, "#f9cd96")

# Далекі пласкі пагорби; головні терикони мають крутіші, ламані схили.
def silhouette(contour, shade):
    base = [(contour[0][0], -112), *contour, (contour[-1][0], -112)]
    line(base, shade, 1, shade)

silhouette([(-260, -38), (-217, -44), (-184, -32), (-150, -37),
        (-114, -22), (-89, -32), (-62, -35), (-32, -19),
        (8, -34), (46, -29), (83, -40), (113, -30),
        (154, -42), (189, -34), (226, -43), (260, -36)], "#8d777e")
silhouette([(-260, -59), (-215, -59), (-183, -52), (-163, -25),
        (-148, -7), (-135, -8), (-126, -13), (-103, -35),
        (-77, -56), (-37, -62), (1, -68)], "#72596a")
silhouette([(49, -63), (78, -57), (94, -48), (109, -28), (124, -13),
        (144, 4), (158, 5), (172, -9), (198, -42), (213, -48),
        (241, -57), (260, -58)], "#705a69")

left_side = [(-218, -107), (-191, -96), (-165, -79), (-146, -57),
         (-128, -54), (-109, -28), (-91, -1), (-80, 17),
         (-70, 21), (-53, 21), (-45, 16)]
right_side = [(-45, 16), (-17, -1), (8, -33), (21, -39),
          (47, -66), (68, -70), (103, -98), (122, -110)]
silhouette(left_side + right_side[1:], "#42374a")
line(left_side + [(-58, -8), (-52, -29), (-61, -50), (-48, -72), (-41, -108)],
     "#815f59", 1, "#815f59")

# Смуги підкреслюють уступи та напрям схилів.
for ledge, shade in [
    ([(-150, -69), (-132, -66), (-119, -59), (-101, -59), (-85, -60)], "#aa7b67"),
    ([(-126, -48), (-115, -41), (-102, -40), (-86, -43), (-72, -40)], "#a57763"),
    ([(-101, -18), (-93, -12), (-78, -10), (-66, -12)], "#aa7b67"),
    ([(-62, 3), (-45, -2), (-29, -13), (-13, -18)], "#71505a"),
    ([(-52, -31), (-33, -37), (-15, -41), (4, -52), (21, -53)], "#67505d"),
    ([(-43, -60), (-21, -64), (-3, -71), (18, -73), (42, -85)], "#69515e"),
]:
    line(ledge, shade, 2)

# На передньому плані тіні й сухі трави ведуть погляд до териконів.
line([(-260, -109), (-186, -113), (-144, -105), (-84, -112), (-23, -106),
      (31, -115), (84, -102), (155, -110), (222, -100), (260, -103),
      (260, -260), (-260, -260)], "#343649", 1, "#343649")
line([(-260, -179), (-179, -155), (-103, -172), (-60, -173), (10, -161),
      (56, -181), (104, -181), (188, -153), (260, -169),
      (260, -260), (-260, -260)], "#272e42", 1, "#272e42")
line([(-260, -143), (-178, -132), (-93, -143), (-48, -141), (18, -127),
      (62, -122), (105, -130), (128, -128), (166, -120), (216, -126)],
     "#867078", 2)

random.seed(15)
spread = random
for i in range(41):
    x = spread.randint(-250, 250)
    y = spread.randint(-255, -169)
    height = spread.randint(6, 27)
    lean = spread.randint(-8, 10)
    shade = spread.choice(["#977a69", "#7b675d", "#626370", "#544c5c"])
    line([(x, y), (x + lean, y + height)], shade, 1)
    if i % 3 == 0:
        line([(x, y + height / 2), (x - 6, y + height)], shade, 1)

screen.update()
turtle.done()
