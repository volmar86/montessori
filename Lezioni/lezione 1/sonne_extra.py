# ============================================================
#  DIE SONNE — Extra: lange und kurze Strahlen im Wechsel
#
#  Neu: if i % 2 == 0:   (der Rest beim Teilen durch 2 ist 0,
#  also ist i gerade: 0, 2, 4, ...)
# ============================================================

from turtle import *

radius = 60
strahlen = 16         # bei ungerader Zahl passt der Wechsel nicht ganz!
lang = 55
kurz = 25
abstand = 15

winkel = 360 / strahlen

setup(500, 500)
bgcolor("lightskyblue")
speed(0)
hideturtle()

penup()
goto(0, -radius)
setheading(0)
color("orange", "yellow")
pensize(3)
pendown()
begin_fill()
circle(radius)
end_fill()
penup()

goto(0, 0)
setheading(0)

for i in range(strahlen):
    if i % 2 == 0:
        laenge = lang
    else:
        laenge = kurz
    penup()
    forward(radius + abstand)
    pendown()
    forward(laenge)
    penup()
    backward(radius + abstand + laenge)
    left(winkel)

done()
