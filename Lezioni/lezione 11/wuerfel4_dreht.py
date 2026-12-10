# ============================================================
#  WÜRFEL 4 — der Würfel dreht sich
#
#  Oben ist alles fertig. NICHT ANFASSEN bis zur Linie.
#  Du schreibst nur unter  "DEIN CODE".
#
#  drehung       so viele Grad ist der Würfel gedreht
#  zeichnen()    malt den Würfel mit der aktuellen drehung neu
# ============================================================

from turtle import *
import time

# ====== EINSTELLUNGEN – hier darfst du Zahlen und Farben ändern ======
laenge = 90                  # so lang ist jede Kante
farbe_oben = "gold"
farbe_links = "orange"
farbe_rechts = "darkorange"
pause = 0.03                 # so lange wartet der Würfel zwischen zwei Bildern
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


# ================== NICHT ANFASSEN bis hierher ==================


# ================== DEIN CODE ==================

drehung = 30
zeichnen()

# Für alle:        Der Würfel dreht sich einmal ganz herum.
#                  Tipp: for drehung in range(0, 360, 5):
#                  Was machen die drei Zahlen? Probier sie aus.
#                  Damit man etwas sieht: time.sleep(pause)
# Etwas mehr:      Er dreht sich schneller, dann langsamer. Welche
#                  Zahl ändert das?
# Herausforderung: Er dreht sich dreimal herum.

done()
