# ============================================================
#  DAS SCHAF — läuft von allein
#
#  gehe(schritte)   das Schaf läuft so viele Schritte geradeaus
#  drehe()          das Schaf dreht sich um
#
#  Du darfst nur das Stück unter "DEIN SCHAF" und
#  "DEIN CODE" ändern.
#  teil(vor, hoch, groesse, farbe)  malt einen Punkt:
#     vor    = wie weit nach vorne (minus = nach hinten)
#     hoch   = wie weit nach oben  (minus = nach unten)
#     groesse = wie dick der Punkt ist
#     farbe  = die Farbe
# ============================================================

from turtle import *
import time

# ====== EINSTELLUNGEN – hier darfst du Zahlen ändern ======
tempo = 3                  # so viele Pixel pro Schritt
masstab = 1.5              # so groß ist das Schaf (1 = klein, 2 = groß)
# ==========================================================

x = -150                   # hier steht das Schaf am Anfang
y = 0
blick = 1                  # 1 = schaut nach rechts, -1 = nach links
phase = 1                  # wechselt alle paar Schritte: so laufen die Beine

setup(700, 500)
bgcolor("lightgreen")
tracer(0)
hideturtle()


def teil(vor, hoch, groesse, farbe):
    penup()
    goto(x + vor * blick * masstab, y + hoch * masstab)
    dot(groesse * masstab, farbe)


# ================== DEIN SCHAF ==================

def schaf():
    # Beine
    teil(-28 + 4 * phase, -36, 10, "black")
    teil(-28 + 4 * phase, -45, 10, "black")
    teil(-9 - 4 * phase, -36, 10, "black")
    teil(-9 - 4 * phase, -45, 10, "black")
    teil(9 + 4 * phase, -36, 10, "black")
    teil(9 + 4 * phase, -45, 10, "black")
    teil(28 - 4 * phase, -36, 10, "black")
    teil(28 - 4 * phase, -45, 10, "black")
    # Wolle
    teil(-30, 0, 44, "white")
    teil(-12, 12, 50, "white")
    teil(12, 10, 50, "white")
    teil(32, 0, 44, "white")
    teil(-12, -8, 50, "white")
    teil(14, -8, 50, "white")
    teil(0, 2, 56, "white")
    teil(-50, 4, 16, "white")
    # Kopf
    teil(50, 8, 30, "black")
    teil(44, 24, 12, "black")
    teil(56, 12, 7, "white")


# ================== NICHT ANFASSEN ab hier ==================

def zeichnen():
    clear()
    schaf()
    update()


def gehe(schritte):
    global x, phase
    for i in range(schritte):
        x = x + blick * tempo
        if i % 5 == 0:
            phase = -phase
        zeichnen()
        time.sleep(0.01)


def drehe():
    global blick
    blick = -blick
    zeichnen()
    time.sleep(0.3)


zeichnen()


# ================== DEIN CODE ==================

for i in range(3):
    gehe(100)
    drehe()

done()
