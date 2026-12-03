# -*- coding: utf-8 -*-
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape, portrait
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, black

BLU = HexColor("#1f5c8b"); AMBRA = HexColor("#9a6413"); GRIGIO = HexColor("#777777")
VIOLETT = HexColor("#7b3fa0"); NERO = HexColor("#1c1c1c"); VERDE = HexColor("#146B52")
ROSSO = HexColor("#b3261e"); GRIGIO_CH = HexColor("#bbbbbb")

OUT = "/home/claude/out/lektion10/Python_spielen_Druckvorlagen.pdf"
c = canvas.Canvas(OUT, pagesize=landscape(A4))
W, H = landscape(A4)
CW = 0.6  # Courier: Breite pro Zeichen = 0.6 * Schriftgroesse

def kopf(txt):
    c.setFillColor(GRIGIO); c.setFont("Helvetica", 10)
    c.drawString(12 * mm, H - 10 * mm, txt)

# ---------- Seite 1: das FOR-Blatt ----------
kopf("Python spielen · Blatt 1 von 6 · FOR — hält die Person, die die Schleife ist")
fs = 44
cw = CW * fs
rahmen = 64 * mm
gap = 4 * mm
tw = 15 * cw + gap + rahmen + gap + 2 * cw
x0 = (W - tw) / 2
ym = H / 2 + 8 * mm           # Mitte des Rahmens
yb = ym - fs * 0.35          # Grundlinie
c.setFont("Courier-Bold", fs)
c.setFillColor(BLU);   c.drawString(x0, yb, "for")
c.setFillColor(AMBRA); c.drawString(x0 + 4 * cw, yb, "i")
c.setFillColor(GRIGIO); c.drawString(x0 + 6 * cw, yb, "in")
c.setFillColor(VIOLETT); c.drawString(x0 + 9 * cw, yb, "range(")
xr = x0 + 15 * cw + gap
c.setStrokeColor(VIOLETT); c.setLineWidth(2); c.setDash(6, 4)
c.rect(xr, ym - rahmen / 2, rahmen, rahmen, stroke=1, fill=0)
c.setDash()
c.setFillColor(NERO); c.setFont("Courier-Bold", fs)
c.drawString(xr + rahmen + gap, yb, "):")
# Namen unter den Woertern
c.setFont("Helvetica-Bold", 16)
c.setFillColor(BLU);   c.drawString(x0, ym - 48 * mm, "WIEDERHOLE")
c.setFillColor(AMBRA); c.drawString(x0 + 4 * cw - 2 * mm, ym - 56 * mm, "ZÄHLER")
c.setFillColor(VIOLETT); c.drawCentredString(xr + rahmen / 2, ym - rahmen / 2 - 9 * mm, "WIE OFT")
c.setFont("Helvetica", 12); c.setFillColor(VIOLETT)
c.drawCentredString(xr + rahmen / 2, ym - rahmen / 2 - 15 * mm, "(Kärtchen hier hinein)")
# Regel unten
c.setFillColor(NERO); c.setFont("Helvetica-Bold", 18)
c.drawString(12 * mm, 40 * mm, "Wenn Python zu dir kommt:")
c.setFont("Helvetica", 16)
c.drawString(12 * mm, 31 * mm, "•  Zähle die ausgemalten Kreise auf dem ZÄHLER-Blatt.")
c.drawString(12 * mm, 23 * mm, "•  Weniger als die Zahl im Rahmen?   →   «Noch einmal!»   (Python geht in den Block)")
c.drawString(12 * mm, 15 * mm, "•  Gleich viele?   →   «Vorbei!»   (Python geht zur ersten Zeile ohne Einrückung)")
c.showPage()

# ---------- Seiten 2-4: Code-Blaetter ----------
def codeblatt(nr, zeile, wort, geste, extra):
    kopf("Python spielen · Blatt %d von 6 · %s" % (nr, wort.upper()))
    fs2 = 54
    cw2 = CW * fs2
    breite = len(zeile) * cw2
    x = (W - breite) / 2
    c.setFont("Courier-Bold", fs2); c.setFillColor(NERO)
    c.drawString(x, H / 2 + 10 * mm, zeile)
    c.setFont("Helvetica-Bold", 24); c.setFillColor(VERDE)
    c.drawCentredString(W / 2, H / 2 - 22 * mm, geste)
    c.setFont("Helvetica", 15); c.setFillColor(GRIGIO)
    c.drawCentredString(W / 2, 38 * mm, "Python berührt dich:  sag das Wort zwischen den Anführungszeichen — und mach die Geste.")
    c.drawCentredString(W / 2, 28 * mm, extra)
    c.showPage()

codeblatt(2, 'print("klatschen")', "klatschen", "Geste: in die Hände klatschen",
          "Du stehst einen Schritt weiter rechts als  for :  das ist die Einrückung (Tab).")
codeblatt(3, 'print("stampfen")', "stampfen", "Geste: mit dem Fuß stampfen",
          "Du stehst einen Schritt weiter rechts als  for :  das ist die Einrückung (Tab).")
codeblatt(4, 'print("fertig")', "fertig", "Geste: beide Arme hoch und «fertig!»",
          "Wo du stehst, sagt der Spielleiter: auf der Linie von  for  (draußen) oder einen Schritt rechts (drinnen).")

# ---------- Seite 5: ZAEHLER ----------
kopf("Python spielen · Blatt 5 von 6 · ZÄHLER — hält ein Zuschauer")
c.setFillColor(NERO); c.setFont("Helvetica-Bold", 40)
c.drawCentredString(W / 2, H - 40 * mm, "ZÄHLER")
c.setFont("Helvetica", 17); c.setFillColor(GRIGIO)
c.drawCentredString(W / 2, H - 52 * mm, "Jedes Mal, wenn Python in den Block geht (die eingerückten Zeilen): einen Kreis ausmalen.")
d = 34 * mm; luecke = 9 * mm; n = 6
gesamt = n * d + (n - 1) * luecke
xs = (W - gesamt) / 2
c.setStrokeColor(NERO); c.setLineWidth(2.5)
for k in range(n):
    c.circle(xs + k * (d + luecke) + d / 2, H / 2 - 5 * mm, d / 2, stroke=1, fill=0)
c.setFillColor(NERO); c.setFont("Helvetica-Bold", 18)
c.drawString(12 * mm, 40 * mm, "Kontrolle am Ende der Runde:")
c.setFont("Helvetica", 16)
c.drawString(12 * mm, 31 * mm, "•  Wie viele Kreise sind ausgemalt?  Wie viele Wörter hast du im Heft?")
c.drawString(12 * mm, 23 * mm, "•  Die ausgemalten Kreise = die Zahl auf dem Kärtchen im  for -Rahmen.")
c.drawString(12 * mm, 15 * mm, "•  Neue Runde: alle Kreise mit Radiergummi löschen (oder ein neues Blatt).")
c.showPage()

# ---------- Seite 6: Kaertchen (Hochformat) ----------
c.setPageSize(portrait(A4))
PW, PH = portrait(A4)
c.setFillColor(GRIGIO); c.setFont("Helvetica", 10)
c.drawString(12 * mm, PH - 10 * mm, "Python spielen · Blatt 6 von 6 · KÄRTCHEN «WIE OFT» — ausschneiden (60 × 60 mm), in den Rahmen auf dem for-Blatt legen")
karte = 60 * mm
spalten, zeilen = 3, 4
x00 = (PW - spalten * karte) / 2
y00 = (PH - zeilen * karte) / 2 - 4 * mm
zahlen = [3, 3, 3, 0, 0, 2, 2, 1, 4, 5, 5, 6]
c.setStrokeColor(GRIGIO_CH); c.setLineWidth(0.6); c.setDash(3, 3)
for zeile in range(zeilen):
    for sp in range(spalten):
        x = x00 + sp * karte
        y = y00 + (zeilen - 1 - zeile) * karte
        c.rect(x, y, karte, karte, stroke=1, fill=0)
c.setDash()
for idx, z in enumerate(zahlen):
    zeile, sp = divmod(idx, spalten)
    x = x00 + sp * karte
    y = y00 + (zeilen - 1 - zeile) * karte
    c.setFillColor(VIOLETT); c.setFont("Helvetica-Bold", 110)
    c.drawCentredString(x + karte / 2, y + karte / 2 - 14 * mm, str(z))
    c.setFont("Helvetica-Bold", 9)
    c.drawCentredString(x + karte / 2, y + 4 * mm, "WIE OFT")
c.showPage()
c.save()
print("ok", OUT)
