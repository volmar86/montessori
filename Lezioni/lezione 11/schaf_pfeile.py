# ============================================================
#  DAS SCHAF — mit Pfeiltasten steuern
#
#  Steuerung:  Pfeil rechts / links = laufen
#              Pfeil hoch / runter  = hoch / runter
#
#  WICHTIG: Klick einmal ins Fenster, damit die Tasten gehen.
#
#  Du darfst nur das Stück unter "DEIN SCHAF" ändern.
#  teil(vor, hoch, groesse, farbe)  malt einen Punkt:
#     vor    = wie weit nach vorne (minus = nach hinten)
#     hoch   = wie weit nach oben  (minus = nach unten)
#     groesse = wie dick der Punkt ist
#     farbe  = die Farbe
# ============================================================

from turtle import *

# ====== EINSTELLUNGEN – hier darfst du Zahlen ändern ======
schritt = 12               # so weit läuft das Schaf bei jedem Tastendruck
masstab = 1.5              # so groß ist das Schaf (1 = klein, 2 = groß)
# ==========================================================

x = 0                      # hier steht das Schaf
y = 0
blick = 1                  # 1 = schaut nach rechts, -1 = nach links
phase = 1                  # wechselt bei jedem Schritt: so laufen die Beine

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


def nach_rechts():
    global x, blick, phase
    blick = 1
    x = x + schritt
    phase = -phase
    zeichnen()


def nach_links():
    global x, blick, phase
    blick = -1
    x = x - schritt
    phase = -phase
    zeichnen()


def nach_oben():
    global y, phase
    y = y + schritt
    phase = -phase
    zeichnen()


def nach_unten():
    global y, phase
    y = y - schritt
    phase = -phase
    zeichnen()


onkeypress(nach_rechts, "Right")
onkeypress(nach_links, "Left")
onkeypress(nach_oben, "Up")
onkeypress(nach_unten, "Down")
listen()

zeichnen()
done()
