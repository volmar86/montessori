# ============================================================
#  WÜRFEL 3 — der Boden aus Würfeln
#
#  Oben ist alles fertig. NICHT ANFASSEN bis zur Linie.
#  Du schreibst nur unter  "DEIN CODE".
#
#  wuerfel()      malt einen Würfel dahin, wo der Stift gerade ist
#  springe(x, y)  geht ohne Strich zum Punkt x, y
# ============================================================

from turtle import *

# ====== EINSTELLUNGEN – hier darfst du Zahlen und Farben ändern ======
laenge = 30                  # so lang ist jede Kante
farbe_oben = "gold"
farbe_links = "orange"
farbe_rechts = "darkorange"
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


# ================== NICHT ANFASSEN bis hierher ==================


# ================== DEIN CODE ==================

springe(-200, 200)
wuerfel()

# Für alle:        Eine ganze Reihe Würfel. Nach jedem Würfel geht es
#                  um  breite  nach rechts.  Tipp: for i in range(...)
# Etwas mehr:      Eine zweite Reihe darunter. Sie fängt um  breite / 2
#                  weiter rechts an.
# Herausforderung: Der ganze Boden: viele Reihen.

done()
