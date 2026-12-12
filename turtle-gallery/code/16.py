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

# Мелітопольська черешня. Ботанічний етюд з двома плодами.
def curve(p0, p1, p2, p3, step_count=18):
    """Точки кубічної кривої Безьє: початок, дві опори, кінець."""
    return [tuple((1-t)**3*p0[k] + 3*(1-t)**2*t*p1[k]
                  + 3*(1-t)*t*t*p2[k] + t**3*p3[k] for k in (0, 1))
            for t in (i / step_count for i in range(step_count + 1))]

# Кілька великих м'яких плям створюють враження саду поза фокусом.
for radius, shade in [(218, "#172e42"), (184, "#1b3547"), (151, "#203d4d")]:
    dot(-31, 14, radius, shade)
for x, y, r, shade in [
    (-187, 134, 34, "#294552"), (151, 135, 29, "#294755"),
    (206, -5, 17, "#355454"), (-196, -92, 24, "#2c484d"),
    (168, -141, 31, "#29434d"), (-141, -156, 12, "#375458"),
    (72, 195, 19, "#2f4a51"), (189, 62, 14, "#2d4b50"),
]:
    dot(x, y, r, shade)

def leaf(base, point_tip, scene_width, dark, light):
    """Дві зубчасті половинки і спільна центральна жилка."""
    x, y = base
    dx, dy = point_tip[0]-x, point_tip[1]-y
    length = sqrt(dx*dx + dy*dy)
    nx, ny = -dy/length, dx/length

    def scene_point(t, side, edge=1):
        w = scene_width * sin(pi*t)**0.85 * edge * side
        return (x + dx*t + nx*w, y + dy*t + ny*w)

    for side, shade in [(1, light), (-1, dark)]:
        teeth = [scene_point(i/30, side, 0.83 if i % 2 else 1)
                 for i in range(31)]
        line(teeth, "#234936", 1, shade)
        for j in range(2, 10):
            t = j / 12
            line([scene_point(t-.085, 0), scene_point(t, side, .85)], "#83a86b", 1)
    line([base, point_tip], "#a7ba79", 2)

leaf((45, 133), (-194, 154), 42, "#32583d", "#537d4c")
leaf((52, 134), (205, 69), 34, "#30573c", "#5d8650")

# Тонкі плодоніжки мають спільне місце кріплення на гілці.
line(curve((-99, -31), (-79, 40), (-19, 88), (49, 140)), "#7f8951", 6)
line(curve((75, -47), (88, 22), (70, 96), (49, 140)), "#a3a96d", 7)
line(curve((73, -46), (84, 26), (69, 98), (47, 139)), "#c7be7d", 2)
line(curve((37, 138), (70, 143), (95, 158), (134, 175)), "#66503b", 11)
line(curve((37, 141), (70, 146), (95, 161), (134, 178)), "#9b835c", 3)

def fruit(x, y, scale, palette):
    """Природна западинка зверху і м'яка світлотінь від темного краю."""
    def shell(k, offset):
        shape = (curve((0, 37), (-44, 68), (-71, 35), (-65, -8))
               + curve((-65, -8), (-54, -65), (-17, -75), (12, -65))[1:]
               + curve((12, -65), (48, -59), (76, -22), (64, 21))[1:]
               + curve((64, 21), (57, 51), (27, 57), (0, 37))[1:])
        return [(x+scale*(k*a+offset), y+scale*(k*b-offset/2))
                for a, b in shape]
    for k, offset, shade in zip((1, .89, .76, .63, .48), (0, -4, -10, -15, -19), palette):
        line(shell(k, offset), shade, 1, shade)
    ellipse(x-30*scale, y+18*scale, 16*scale, 6*scale,
            "#ffafa0", 38, "#ffafa0", 1)
    ellipse(x-34*scale, y+22*scale, 8*scale, 3*scale,
            "#ffd8b9", 38, "#ffd8b9", 1)

fruit(-102, -71, .93, ["#52172b", "#771a32", "#96253d", "#b53346", "#d54b50"])
fruit(70, -88, 1.15, ["#59162d", "#841932", "#a5223c", "#c83348", "#e95155"])

screen.update()
turtle.done()
