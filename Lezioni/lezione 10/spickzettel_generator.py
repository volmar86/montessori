# -*- coding: utf-8 -*-
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor

BREITE, HOEHE = landscape(A4)
PANEL = BREITE / 2

VERDE = HexColor("#146B52")
AMBRA = HexColor("#9a6413")
AMBRA_CHIARO = HexColor("#fbecd8")
BLU = HexColor("#1f5c8b")
BLU_CHIARO = HexColor("#e4eff7")
ROSSO = HexColor("#b3261e")
GRIGIO = HexColor("#777777")
NERO = HexColor("#1c1c1c")
VIOLETT = HexColor("#7b3fa0")

X = 10 * mm
LARG = PANEL - 20 * mm


def titolo(c, x0, y, testo):
    c.setFillColor(VERDE)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(x0 + X, y, testo)
    return y - 4.6 * mm


def riga(c, x0, y, comando, glossa):
    c.setFillColor(NERO)
    c.setFont("Courier-Bold", 8.5)
    c.drawString(x0 + X + 2 * mm, y, comando)
    c.setFillColor(GRIGIO)
    c.setFont("Helvetica", 7)
    c.drawString(x0 + 52 * mm, y, glossa)
    return y - 4.4 * mm


def riquadro(c, x0, y, altezza, righe, bordo, sfondo, titolo_grassetto=True):
    c.setFillColor(sfondo)
    c.setStrokeColor(bordo)
    c.setLineWidth(0.7)
    c.roundRect(x0 + X, y - altezza + 4 * mm, LARG, altezza, 2 * mm, stroke=1, fill=1)
    c.setFillColor(bordo)
    for i, testo in enumerate(righe):
        c.setFont("Helvetica-Bold" if (i == 0 and titolo_grassetto) else "Helvetica", 7.5)
        c.drawString(x0 + X + 2.5 * mm, y - i * 4 * mm, testo)
    return y - altezza - 2 * mm



GRUEN_CHIARO = HexColor("#dcefe6")
GRAU_CHIARO = HexColor("#f2f2f2")


def schleife(c, x0, y):
    """Der Kasten mit der Schleife: Beispiel, Klammer, drei Regeln."""
    y = titolo(c, x0, y, "SCHLEIFE — ZEILEN WIEDERHOLEN")
    zeile = 5.2 * mm
    kopf = 5.6 * mm                      # Abstand von der Oberkante zur ersten Grundlinie
    hoehe = 3 * zeile + 3.6 * mm
    oben = y + 3.2 * mm                  # Oberkante des Kastens
    c.setFillColor(GRAU_CHIARO)
    c.setStrokeColor(HexColor("#cccccc"))
    c.setLineWidth(0.5)
    c.roundRect(x0 + X, oben - hoehe, LARG, hoehe, 2 * mm, stroke=1, fill=1)

    xc = x0 + X + 4 * mm                 # linker Rand des Codes
    zeichenbreite = 0.6 * 9.5            # Courier: 0.6 Schriftgrösse pro Zeichen (pt)
    y1 = oben - kopf
    y2 = y1 - zeile
    y3 = y2 - zeile
    # der eingerückte Block bekommt einen grünen Hintergrund
    c.setFillColor(GRUEN_CHIARO)
    c.rect(xc - 1.5 * mm, y3 - 1.6 * mm, 4 * zeichenbreite + 14 * zeichenbreite + 2 * mm, 2 * zeile, stroke=0, fill=1)

    c.setFillColor(NERO)
    c.setFont("Courier-Bold", 9.5)
    # die drei Wörter bekommen je eine Farbe (passend zur Legende unten)
    c.setFillColor(BLU)
    c.drawString(xc, y1, "for")
    c.setFillColor(AMBRA)
    c.drawString(xc + 4 * zeichenbreite, y1, "i")
    c.setFillColor(GRIGIO)
    c.drawString(xc + 6 * zeichenbreite, y1, "in")
    c.setFillColor(VIOLETT)
    c.drawString(xc + 9 * zeichenbreite, y1, "range(8)")
    c.setFillColor(NERO)
    c.drawString(xc + 17 * zeichenbreite, y1, ":")
    c.drawString(xc, y2, "    forward(50)")
    c.drawString(xc, y3, "    right(45)")

    # Klammer um die zwei eingerückten Zeilen
    xk = xc + 4 * zeichenbreite + 14 * zeichenbreite + 4 * mm
    c.setStrokeColor(VERDE)
    c.setLineWidth(0.9)
    top, bot = y2 + 3 * mm, y3 - 1.2 * mm
    c.line(xk, top, xk, bot)
    c.line(xk - 1.6 * mm, top, xk, top)
    c.line(xk - 1.6 * mm, bot, xk, bot)
    c.line(xk, (top + bot) / 2, xk + 3 * mm, (top + bot) / 2)
    c.setFillColor(VERDE)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(xk + 4.5 * mm, (top + bot) / 2 + 0.8 * mm, "eingerückt = wird")
    c.drawString(xk + 4.5 * mm, (top + bot) / 2 - 3 * mm, "8 Mal wiederholt")

    # Legende: jedes Wort hat einen Namen
    y = oben - hoehe - 4.6 * mm
    for token, farbe, name, text in [
        ("for", BLU, "WIEDERHOLE", "so fängt jede Schleife an"),
        ("i", AMBRA, "ZÄHLER", "zählt die Runden:  0, 1, 2, 3 ..."),
        ("in", GRIGIO, "IN", "bleibt immer so"),
        ("range(8)", VIOLETT, "WIE OFT", "die Zahl in der Klammer = so oft  (8 Mal)"),
    ]:
        c.setFillColor(farbe)
        c.setFont("Courier-Bold", 8.5)
        c.drawString(x0 + X + 1.5 * mm, y, token)
        c.setFont("Helvetica-Bold", 7.5)
        c.drawString(x0 + X + 21 * mm, y, name)
        c.setFillColor(NERO)
        c.setFont("Helvetica", 7.5)
        c.drawString(x0 + X + 41 * mm, y, text)
        y -= 4.4 * mm

    y -= 1.2 * mm
    c.setFillColor(NERO)
    for teil in [
        ("1.", "Am Ende der for-Zeile steht ein Doppelpunkt  :  (Umschalt + Punkt-Taste)."),
        ("2.", "Was wiederholt wird, steht eingerückt darunter (Tab-Taste)."),
        ("3.", "Eine Zeile ohne Einrückung kommt danach und läuft nur 1 Mal."),
    ]:
        c.setFont("Helvetica-Bold", 7.5)
        c.drawString(x0 + X + 1 * mm, y, teil[0])
        c.setFont("Helvetica", 7.5)
        c.drawString(x0 + X + 5 * mm, y, teil[1])
        y -= 4 * mm
    return y


def pannello_uno(c, x0):
    y = HOEHE - 14 * mm
    c.setFillColor(VERDE)
    c.setFont("Helvetica-Bold", 13)
    c.drawString(x0 + X, y, "SPICKZETTEL · turtle")
    y -= 5 * mm
    c.setFillColor(GRIGIO)
    c.setFont("Helvetica-Oblique", 7.5)
    c.drawString(x0 + X, y, "Name: ______________________")
    y -= 8 * mm

    y = titolo(c, x0, y, "IMMER SO")
    y = riga(c, x0, y, "from turtle import *", "die erste Zeile")
    y = riga(c, x0, y, "done()", "die letzte Zeile")
    y -= 2.5 * mm

    y = titolo(c, x0, y, "GEHEN")
    y = riga(c, x0, y, "forward(100)", "vorwärts")
    y = riga(c, x0, y, "backward(100)", "rückwärts, ohne sich zu drehen")
    y -= 2.5 * mm

    y = titolo(c, x0, y, "DREHEN")
    y = riga(c, x0, y, "right(90)", "nach rechts")
    y = riga(c, x0, y, "left(90)", "nach links")
    y = riga(c, x0, y, "setheading(90)", "0 rechts · 90 oben · 180 links · 270 unten")
    y -= 2.5 * mm

    y = titolo(c, x0, y, "SPRINGEN, OHNE ZU ZEICHNEN")
    y = riga(c, x0, y, "penup()", "Stift hoch")
    y = riga(c, x0, y, "goto(x, y)", "die Mitte ist (0, 0)")
    y = riga(c, x0, y, "pendown()", "Stift runter")
    y -= 2.5 * mm

    y = titolo(c, x0, y, "STIFT")
    y = riga(c, x0, y, "pensize(4)", "wie dick")
    y -= 3 * mm

    y = schleife(c, x0, y)
    y -= 3 * mm

    y = riquadro(c, x0, y, 17 * mm, [
        "EIN BLOCK, DANN PLAY.",
        "Nicht dreißig Zeilen schreiben und dann erst",
        "schauen. Drei Zeilen, Play, schauen."], BLU, BLU_CHIARO)

    y -= 3 * mm
    c.setFillColor(ROSSO)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(x0 + X, y, "NIEMALS die Datei turtle.py nennen!")
    print("front: letzte y (mm)", y / mm)


def pannello_due(c, x0):
    y = HOEHE - 14 * mm
    c.setFillColor(VERDE)
    c.setFont("Helvetica-Bold", 13)
    c.drawString(x0 + X, y, "FARBE, RUNDUNGEN, FEHLER")
    y -= 9 * mm

    y = titolo(c, x0, y, "FARBE")
    y = riga(c, x0, y, 'color("red")', "welche Farbe")
    y = riga(c, x0, y, "begin_fill()", "ab hier füllen")
    y = riga(c, x0, y, "end_fill()", "fertig füllen")
    y -= 1.5 * mm

    c.setFillColor(GRIGIO)
    c.setFont("Helvetica", 7)
    c.drawString(x0 + X + 2 * mm, y, "Die Farben heißen englisch:")
    y -= 4.2 * mm
    c.setFillColor(NERO)
    c.setFont("Courier-Bold", 8)
    c.drawString(x0 + X + 2 * mm, y, "red   blue   green   yellow")
    y -= 4.2 * mm
    c.drawString(x0 + X + 2 * mm, y, "orange  black  white  brown")
    y -= 6 * mm

    y = titolo(c, x0, y, "RUNDUNGEN")
    y = riga(c, x0, y, "circle(50)", "ganzer Kreis, Radius 50")
    y = riga(c, x0, y, "circle(50, 180)", "Radius 50, nur 180° davon")
    y = riga(c, x0, y, "circle(-50, 180)", "Bauch auf der anderen Seite")
    y -= 3.5 * mm

    y = riquadro(c, x0, y, 17 * mm, [
        "circle(RADIUS, Grad) — die erste Zahl ist der Radius.",
        "Die Schildkröte steht am Rand, nicht in der Mitte.",
        "Plus = Mittelpunkt links.   Minus = Mittelpunkt rechts."], AMBRA, AMBRA_CHIARO)

    y -= 2 * mm
    y = titolo(c, x0, y, "AUF DER TASTATUR")
    c.setFillColor(NERO)
    c.setFont("Courier-Bold", 8.5)
    c.drawString(x0 + X + 2 * mm, y, '(  Umschalt+8      )  Umschalt+9')
    y -= 4.4 * mm
    c.drawString(x0 + X + 2 * mm, y, '"  Umschalt+2      *  Umschalt++')
    y -= 4.4 * mm
    c.drawString(x0 + X + 2 * mm, y, ':  Umschalt+.      Tab-Taste = einrücken')
    y -= 9 * mm

    y = riquadro(c, x0, y, 17 * mm, [
        "WENN ES ROT WIRD:",
        "Lies die Zahl. Geh auf die Zeile.",
        "Lies sie laut vor — man hört den Fehler."], ROSSO, HexColor("#fdeceb"))

    y -= 3 * mm
    y = titolo(c, x0, y, "MEINE BEFEHLE")
    c.setStrokeColor(HexColor("#cccccc"))
    c.setLineWidth(0.4)
    for i in range(5):
        y -= 5.6 * mm
        c.line(x0 + X + 2 * mm, y, x0 + PANEL - 10 * mm, y)
    print("back: letzte y (mm)", y / mm)


c = canvas.Canvas("/home/claude/out/spickzettel.pdf", pagesize=landscape(A4))
pannello_uno(c, 0)
pannello_due(c, PANEL)
c.setStrokeColor(HexColor("#bbbbbb"))
c.setLineWidth(0.5)
c.setDash(3, 3)
c.line(PANEL, 6 * mm, PANEL, HOEHE - 6 * mm)
c.setDash()
c.setFillColor(GRIGIO)
c.setFont("Helvetica", 6.5)
c.drawCentredString(PANEL, 4 * mm, "an der Linie falten — gefaltet ist es A5 und passt ins Heft")
c.showPage()
c.save()