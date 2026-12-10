# ============================================================
#  WÜRFEL 4 — Lösung: der Würfel dreht sich
# ============================================================

from turtle import *
import time

# ====== EINSTELLUNGEN – hier darfst du Zahlen und Farben ändern ======
laenge = 90                  # so lang ist jede Kante
farbe_oben = "gold"
farbe_links = "orange"
farbe_rechts = "darkorange"
pause = 0.03                 # so lange wartet der Würfel zwischen zwei Bildern
runden = 3                   # so oft dreht er sich ganz herum
# =====================================================================

drehung = 0

setup(600, 600)
bgcolor("white")
tracer(0)
hideturtle()
pensize(2)
pencolor("black")


def seite(farbe, richtung):
    setheading(richtung + drehung)
    fillcolor(farbe)
    begin_fill()
    for i in range(2):
        forward(laenge)
        left(120)
        forward(laenge)
        left(60)
    end_fill()


def zeichnen():
    clear()
    penup()
    goto(0, 0)
    pendown()
    seite(farbe_oben, 30)
    seite(farbe_links, 150)
    seite(farbe_rechts, 270)
    update()


# ================== DEIN CODE ==================

for runde in range(runden):
    for drehung in range(0, 360, 5):
        zeichnen()
        time.sleep(pause)

done()
