# ============================================================
#  WÜRFEL 3 — Lösung: der Boden aus Würfeln
# ============================================================

from turtle import *

# ====== EINSTELLUNGEN – hier darfst du Zahlen und Farben ändern ======
laenge = 30                  # so lang ist jede Kante
farbe_oben = "gold"
farbe_links = "orange"
farbe_rechts = "darkorange"
spalten = 8                  # so viele Würfel pro Reihe
reihen = 8                   # so viele Reihen
# =====================================================================

breite = laenge * 1.732      # so breit ist ein Würfel
hoehe = laenge * 1.5         # so weit gehst du für die nächste Reihe nach unten

setup(600, 600)
bgcolor("white")
speed(0)
hideturtle()
pensize(2)
pencolor("black")


def seite(farbe, richtung):
    setheading(richtung)
    fillcolor(farbe)
    begin_fill()
    for i in range(2):
        forward(laenge)
        left(120)
        forward(laenge)
        left(60)
    end_fill()


def wuerfel():
    seite(farbe_oben, 30)
    seite(farbe_links, 150)
    seite(farbe_rechts, 270)


def springe(x, y):
    penup()
    goto(x, y)
    pendown()


# ================== DEIN CODE ==================

for reihe in range(reihen):
    for spalte in range(spalten):
        x = -200 + spalte * breite + (reihe % 2) * breite / 2
        y = 200 - reihe * hoehe
        springe(x, y)
        wuerfel()

done()
