from qturtle_app.svg_turtle_class import SVGTurtle
import math

# Turtle erstellen und konfigurieren
t = SVGTurtle(width=400, height=400)
t.speed(0)


def drawPunkte_Lines(P1, P2, P3):
    """Punkte Verbinden"""
    t.pencolor("black")
    t.teleport(P1)
    t.goto(P2)
    t.teleport(P1)
    t.goto(P3)


def schnittpunkt(P1, P2, P3, P4):
    """Schnittpunkt der Geraden P1-P2 und P3-P4"""
    # print(P1)
    # print(P2)
    # print(P3)
    # print(P4)
    x1 = getX(P1)
    x3 = getX(P3)
    y1 = getY(P1)
    y3 = getY(P3)
    y21 = getY(P1 - P2)
    x21 = getX(P1 - P2)
    x34 = getX(P4 - P3)
    y34 = getY(P4 - P3)
    s = (y21 * (x1 - x3) + x21 * (y3 - y1)) / (x34 * y21 - y34 * x21)

    return Punkt(x3 + s * x34, y3 + s * y34)


def drawSchachbrett(P1, P2, P3, bezier):
    """Zellen zwischen den Linien abwechselnd schwarz/weiß füllen"""
    n = unterteilungen
    r21 = (P1 - P2) / n
    r31 = (P1 - P3) / n

    def A(i):
        return P2 + r21 * i

    def B(i):
        return P3 + r31 * i

    # Gerade i geht von A(i) nach B(n-i-1)
    # i = -1 ist die x-Achse, i = n die y-Achse
    def X(i, k):
        """Schnittpunkt von Gerade i und Gerade k"""
        return schnittpunkt(A(i), B(n - i - 1), A(k), B(n - k - 1))

    t.pencolor("black")
    for i in range(-1, n):
        for k in range(i + 1, n):
            # Zelle zwischen den Geraden i, i+1 und k, k+1
            ecken = [X(i, k), X(i, k + 1), X(i + 1, k + 1)]
            if k > i + 1:
                ecken.append(X(i + 1, k))  # sonst Dreieck an der Kurve

            # Schachbrett: Farbe wechselt mit i + k
            if (i + k) % 2 == 0:
                t.fillcolor("#000000")
            else:
                t.fillcolor("#ffffff")
            t.teleport(ecken[0])
            t.begin_fill()
            for e in ecken[1:]:
                t.goto(e)
            t.goto(ecken[0])
            t.end_fill()


def theL(P1, P2, P3, bezier=False):
    """Zeichne einen Quadranten mit Schachbrettmuster"""
    drawSchachbrett(P1, P2, P3, bezier)
    drawPunkte_Lines(P1, P2, P3)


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


# Hauptprogramm --------------------------------------
if __name__ == "__main__":
    bezier = False

    if bezier:
        t.setFilename("Bsp7-Abschlussarbeit_Bezier_Filled.svg")
    else:
        t.setFilename("Bsp7-Abschlussarbeit_Gerade_Filled.svg")

    L = 250
    unterteilungen = 20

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
