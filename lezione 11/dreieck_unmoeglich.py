# ============================================================
#  DAS UNMÖGLICHE DREIECK
#
#  Oben ist alles fertig. NICHT ANFASSEN bis zur Linie.
#  Du schreibst nur unter  "DEIN CODE".
#
#  balken(x1, x2,  y1, y2,  z1, z2)
#  malt einen Quader (Balken) im Raum. Jede Zahl ist eine Stelle
#  auf einer der drei Achsen x, y, z. Der Balken geht von
#  x1 bis x2, von y1 bis y2 und von z1 bis z2.
# ============================================================

from turtle import *

# ====== EINSTELLUNGEN – hier darfst du Zahlen und Farben ändern ======
einheit = 40                 # so viele Pixel ist eine Einheit lang
farbe_hell = "lightgrey"
farbe_mittel = "darkgrey"
farbe_dunkel = "dimgrey"
verschiebe_x = 0             # Bild nach rechts (plus) oder links (minus) schieben
verschiebe_y = 0             # Bild nach oben (plus) oder unten (minus) schieben
# =====================================================================

setup(600, 600)
bgcolor("white")
speed(0)
hideturtle()
pensize(2)
pencolor("black")


def punkt(x, y, z):
    # rechnet einen Punkt im Raum (x, y, z) auf den Bildschirm um
    bx = (-0.5 * (x + y) + z + 3.5) * einheit + verschiebe_x
    by = (0.866 * (x - y) - 3.03) * einheit + verschiebe_y
    return bx, by


def flaeche(farbe, a, b, c, d):
    fillcolor(farbe)
    penup()
    goto(a)
    pendown()
    begin_fill()
    goto(b)
    goto(c)
    goto(d)
    goto(a)
    end_fill()


def balken(x1, x2, y1, y2, z1, z2):
    # Seite z (hell)
    flaeche(farbe_hell, punkt(x1, y1, z2), punkt(x2, y1, z2),
            punkt(x2, y2, z2), punkt(x1, y2, z2))
    # Seite x (mittel)
    flaeche(farbe_mittel, punkt(x2, y1, z1), punkt(x2, y2, z1),
            punkt(x2, y2, z2), punkt(x2, y1, z2))
    # Seite y (dunkel)
    flaeche(farbe_dunkel, punkt(x1, y2, z1), punkt(x2, y2, z1),
            punkt(x2, y2, z2), punkt(x1, y2, z2))


# ================== NICHT ANFASSEN bis hierher ==================


# ================== DEIN CODE ==================

# Schritt 1: ein Balken. Ändere die Zahlen und schau, was passiert.
balken(0, 8, 0, 1, 0, 1)

# Schritt 2: der zweite und der dritte Balken.
# Nimm das  #  vor den zwei Zeilen weg:
# balken(7, 8, 1, 8, 0, 1)
# balken(7, 8, 7, 8, 1, 8)

# Herausforderung: Mach die Balken dicker (2 statt 1).
# Welche Zahlen musst du in allen drei Zeilen ändern?

done()
