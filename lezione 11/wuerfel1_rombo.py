# ============================================================
#  WÜRFEL 1 — ein Rhombus (eine Seite vom Würfel)
#
#  Aufgabe: Mach daraus einen ganzen Würfel.
#  Ein Würfel hat 3 Seiten, die sich in einem Punkt treffen.
# ============================================================

from turtle import *

laenge = 80          # so lang ist jede Kante

setup(600, 600)
bgcolor("white")
speed(3)
pensize(2)
pencolor("black")

setheading(30)
fillcolor("lightgrey")
begin_fill()
forward(laenge)
left(120)
forward(laenge)
left(60)
forward(laenge)
left(120)
forward(laenge)
left(60)
end_fill()

done()
