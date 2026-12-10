# ============================================================
#  WÜRFEL 2 — Lösung: ein Würfel aus drei Seiten
#
#  Jede Seite ist ein Rhombus: gleiche 8 Zeilen,
#  nur die Richtung (setheading) und die Farbe sind anders.
# ============================================================

from turtle import *

laenge = 80          # so lang ist jede Kante

setup(600, 600)
bgcolor("white")
speed(3)
pensize(2)
pencolor("black")

# ---------- Seite oben (hell) ----------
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

# ---------- Seite links (mittel) ----------
setheading(150)
fillcolor("darkgrey")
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

# ---------- Seite rechts (dunkel) ----------
setheading(270)
fillcolor("dimgrey")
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
