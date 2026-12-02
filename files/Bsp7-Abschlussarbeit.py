from qturtle_app.svg_turtle_class import SVGTurtle
import math

# Turtle erstellen und konfigurieren
t = SVGTurtle(width=400, height=400)
t.speed(0)


def drawPunkte_Lines(P1, P2, P3):
    """Punkte Verbinden"""
    t.teleport(P1)
    t.goto(P2)
    t.teleport(P1)
    t.goto(P3)


def drawGitter(P1, P2, P3, bezier):

    # Richtungsvektoren bestimmen
    r12 = (P2 - P1) / unterteilungen
    r13 = (P1 - P3) / unterteilungen
    # Verbindungen zeichnen
    for i in range(0, unterteilungen):
        t.teleport(P1 + r12 * (i + 1))
        if bezier is False:
            # gerade Linien
            t.goto(P3 + r13 * i)
        else:
            punkte = getBezierPunkte(
                P1 + r12 * (i + 1), P1, P3 + r13 * i, unterteilungen // 3
            )
            for P in punkte:
                t.goto(P)


def nPoly(n, r):
    """generiert ein Polygon mit n Ecken mit Radius r"""
    winkel = 360 / n * math.pi / 180
    mx = t.getX()
    my = t.getY()
    w = 0
    Eckpunkte = []
    # gehe zum ersten Eckpunkt
    t.teleport(mx + r, my)
    for i in range(n + 1):
        x = mx + r * math.cos(w)
        y = my + r * math.sin(w)
        t.goto(x, y)
        w += winkel
        Eckpunkte.append(Punkt(x, y))
    return Eckpunkte


def theL(P1, P2, P3, bezier=True):
    """Zeichne einen Qudranten mit den Vektorlinien"""
    drawPunkte_Lines(P1, P2, P3)
    drawGitter(P1, P2, P3, bezier)


# Hauptprogramm --------------------------------------
if __name__ == "__main__":
    bezier = False

    if bezier:
        t.setFilename("Bsp7-Abschlussarbeit_Bezier.svg")
    else:
        t.setFilename("Bsp7-Abschlussarbeit_Gerade.svg")

    L = 250
    unterteilungen = 30

    origin = Punkt(0, 0)
    ecken = nPoly(6, L)

    # die Ecken so zeichnen wie im Video
    theL(origin, ecken[3], ecken[1], bezier)
    theL(origin, ecken[1], ecken[5], bezier)
    theL(origin, ecken[3], ecken[5], bezier)

    theL(ecken[2], ecken[3], ecken[1], bezier)
    theL(ecken[0], ecken[5], ecken[1], bezier)
    theL(ecken[4], ecken[3], ecken[5], bezier)
    theL(ecken[1], origin, ecken[0], bezier)

    theL(ecken[1], origin, ecken[2], bezier)
    theL(ecken[5], origin, ecken[0], bezier)
    theL(ecken[5], origin, ecken[4], bezier)
    theL(ecken[3], ecken[4], origin, bezier)

    theL(ecken[3], origin, ecken[2], bezier)

    t.save_svg()
