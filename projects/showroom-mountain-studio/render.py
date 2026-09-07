"""Vistas del showroom TMS (escenario B).

Proyeccion geometrica exacta de la sala (7,5 x 5,5 x 2,7 m) con tratamiento
de render: veta por lama, luz volumetrica, sombras de contacto, reflejo en
suelo, vinieta y grano. El mismo codigo de autoria de muros sirve para las
perspectivas y para los alzados acotados.
"""
import math

W, H, F = 1200, 740, 820
RX, RY, RZ = 7.5, 5.5, 2.7

ROBLE     = "#C9A469"
ROBLE_LIN = "#A9803F"
ROBLE_BAL = "#BE9558"
BLANCO    = "#EFEDE7"
BLANCO_S  = "#E7E4DD"
NEGRO     = "#1E2022"
NEGRO_S   = "#2A2D30"
SUELO     = "#C6BEAF"
SUELO_LIN = "#B7AE9F"
TECHO     = "#F2F1ED"
TECHO_LIN = "#DEDBD4"
CRISTAL   = "#C6D5DD"
ESTOR     = "#E6E0D2"
ARENA     = "#C6B79C"
GRIS      = "#8B8F90"
PIZARRA   = "#3C4144"

# materiales que reciben degradado en perspectiva
TELAS = {NEGRO_S: "t0", ARENA: "t1", GRIS: "t2", PIZARRA: "t3",
         ROBLE: "t4", ROBLE_BAL: "t5", NEGRO: "t6"}


def shade(c, k):
    r, g, b = int(c[1:3], 16), int(c[3:5], 16), int(c[5:7], 16)
    f = lambda v: max(0, min(255, int(v * k)))
    return f"#{f(r):02X}{f(g):02X}{f(b):02X}"


def fmt(v):
    return f"{v:.1f}"


def rnd(i):
    """Pseudoaleatorio determinista en [0,1)."""
    return ((i * 2654435761) % 10007) / 10007.0


class Cam:
    def __init__(self, pos, target, f=F, w=W, h=H, horizon=.47):
        self.p, self.f, self.w, self.h = pos, f, w, h
        yaw = math.atan2(target[0] - pos[0], target[1] - pos[1])
        self.fw = (math.sin(yaw), math.cos(yaw))
        self.rt = (math.cos(yaw), -math.sin(yaw))
        self.cy = h * horizon
        self.esp = False

    def depth(self, p):
        return (p[0] - self.p[0]) * self.fw[0] + (p[1] - self.p[1]) * self.fw[1]

    def proj(self, p):
        z = -p[2] if self.esp else p[2]
        dx, dy, dz = p[0] - self.p[0], p[1] - self.p[1], z - self.p[2]
        d = max(dx * self.fw[0] + dy * self.fw[1], .05)
        lat = dx * self.rt[0] + dy * self.rt[1]
        return (self.w / 2 + self.f * lat / d, self.cy - self.f * dz / d)


class Espejo:
    """La misma camara vista desde el reflejo del suelo (z invertida)."""

    def __init__(self, cam):
        self.c = cam
        self.p, self.fw, self.rt, self.f, self.w, self.h, self.cy = (
            cam.p, cam.fw, cam.rt, cam.f, cam.w, cam.h, cam.cy)

    def depth(self, p):
        return self.c.depth(p)

    def proj(self, p):
        dx, dy, dz = p[0] - self.p[0], p[1] - self.p[1], -p[2] - self.p[2]
        d = max(dx * self.fw[0] + dy * self.fw[1], .05)
        lat = dx * self.rt[0] + dy * self.rt[1]
        return (self.w / 2 + self.f * lat / d, self.cy - self.f * dz / d)


def poly(cam, pts, fill, stroke=None, sw=1., op=1., minz=.45):
    if any(cam.depth(p) < minz for p in pts):
        return ""
    s = " ".join(f"{fmt(x)},{fmt(y)}" for x, y in (cam.proj(p) for p in pts))
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ' stroke="none"'
    o = f' opacity="{op}"' if op != 1 else ""
    return f'<polygon points="{s}" fill="{fill}"{st}{o}/>'


def seg(cam, a, b, color, sw=1., op=1., minz=.45):
    if cam.depth(a) < minz or cam.depth(b) < minz:
        return ""
    (x1, y1), (x2, y2) = cam.proj(a), cam.proj(b)
    o = f' opacity="{op}"' if op != 1 else ""
    return (f'<line x1="{fmt(x1)}" y1="{fmt(y1)}" x2="{fmt(x2)}" y2="{fmt(y2)}"'
            f' stroke="{color}" stroke-width="{sw}"{o}/>')


def box(cam, x0, y0, z0, dx, dy, dz, top, side, front, pfx=None):
    def f(c):
        return f"url(#{pfx}{TELAS[c]})" if (pfx and c in TELAS) else c
    caras = [(y0 + dy / 2, [(x0, y0, z0 + dz), (x0 + dx, y0, z0 + dz),
                            (x0 + dx, y0 + dy, z0 + dz), (x0, y0 + dy, z0 + dz)], top),
             (y0, [(x0, y0, z0), (x0 + dx, y0, z0), (x0 + dx, y0, z0 + dz), (x0, y0, z0 + dz)], front)]
    lado = x0 if cam.p[0] < x0 else x0 + dx
    caras.append((y0 + dy / 2, [(lado, y0, z0), (lado, y0 + dy, z0),
                                (lado, y0 + dy, z0 + dz), (lado, y0, z0 + dz)], side))
    caras.sort(key=lambda c: -c[0])
    return "".join(poly(cam, c[1], f(c[2]), stroke=shade(c[2], .8), sw=.5) for c in caras)


def elipse(cam, cx, cy, rx, ry, fill, op=1., z=.002, n=20):
    pts = [(cx + rx * math.cos(t), cy + ry * math.sin(t), z)
           for t in [i * 2 * math.pi / n for i in range(n)]]
    return poly(cam, pts, fill, op=op)


# ---------------------------------------------------------------- pintores
class Persp:
    def __init__(self, cam, origin, rvec, uvec, pfx="", detalle=True):
        self.cam, self.o, self.r, self.u = cam, origin, rvec, uvec
        self.pfx, self.detalle = pfx, detalle

    def P(self, lx, ly):
        return (self.o[0] + self.r[0] * lx / 100 + self.u[0] * ly / 100,
                self.o[1] + self.r[1] * lx / 100 + self.u[1] * ly / 100,
                self.o[2] + self.r[2] * lx / 100 + self.u[2] * ly / 100)

    def f(self, c):
        return f"url(#{self.pfx}{TELAS[c]})" if c in TELAS else c

    def quad(self, pts, fill, stroke=None, sw=.6, op=1, grad=True):
        return poly(self.cam, [self.P(x, y) for x, y in pts],
                    self.f(fill) if grad else fill, stroke, sw, op)

    def rect(self, x, y, w, h, fill, stroke=None, sw=.6, op=1, grad=True):
        return self.quad([(x, y), (x + w, y), (x + w, y + h), (x, y + h)],
                         fill, stroke, sw, op, grad)

    def hline(self, x, y, w, color, sw=1, op=1):
        if not self.detalle:
            return ""
        return seg(self.cam, self.P(x, y), self.P(x + w, y), color, sw, op)

    def vline(self, x, y, h, color, sw=1, op=1):
        if not self.detalle:
            return ""
        return seg(self.cam, self.P(x, y), self.P(x, y + h), color, sw, op)

    def caja(self, x, y, w, h, inner):
        if not self.detalle:
            return ""
        tl, tr, bl = self.P(x, y), self.P(x + w, y), self.P(x, y + h)
        if min(self.cam.depth(tl), self.cam.depth(tr), self.cam.depth(bl)) < .5:
            return ""
        (ox, oy) = self.cam.proj(tl); (rx, ry) = self.cam.proj(tr); (bx, by) = self.cam.proj(bl)
        a, b = (rx - ox) / w, (ry - oy) / w
        c, d = (bx - ox) / h, (by - oy) / h
        return (f'<g transform="matrix({a:.5f},{b:.5f},{c:.5f},{d:.5f},{fmt(ox)},{fmt(oy)})">'
                f'{inner}</g>')


class Plano:
    """Version frontal para los alzados: sin degradados, lectura tecnica."""

    def __init__(self, k=1.):
        self.k, self.detalle = k, True

    def quad(self, pts, fill, stroke=None, sw=.6, op=1, grad=True):
        s = " ".join(f"{x*self.k:.1f},{y*self.k:.1f}" for x, y in pts)
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ' stroke="none"'
        o = f' opacity="{op}"' if op != 1 else ""
        return f'<polygon points="{s}" fill="{fill}"{st}{o}/>'

    def rect(self, x, y, w, h, fill, stroke=None, sw=.6, op=1, grad=True):
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ' stroke="none"'
        o = f' opacity="{op}"' if op != 1 else ""
        return (f'<rect x="{x*self.k:.1f}" y="{y*self.k:.1f}" width="{w*self.k:.1f}"'
                f' height="{h*self.k:.1f}" fill="{fill}"{st}{o}/>')

    def hline(self, x, y, w, color, sw=1, op=1):
        return (f'<line x1="{x*self.k:.1f}" y1="{y*self.k:.1f}" x2="{(x+w)*self.k:.1f}"'
                f' y2="{y*self.k:.1f}" stroke="{color}" stroke-width="{sw}" opacity="{op}"/>')

    def vline(self, x, y, h, color, sw=1, op=1):
        return (f'<line x1="{x*self.k:.1f}" y1="{y*self.k:.1f}" x2="{x*self.k:.1f}"'
                f' y2="{(y+h)*self.k:.1f}" stroke="{color}" stroke-width="{sw}" opacity="{op}"/>')

    def caja(self, x, y, w, h, inner):
        return f'<g transform="translate({x*self.k:.1f},{y*self.k:.1f}) scale({self.k})">{inner}</g>'


# ------------------------------------------------------------- contenido
def prenda(d, x, y, alto, color, ancho=17):
    a = ancho / 2
    o = [d.quad([(x - a + 2, y + 7), (x + a - 2, y + 7), (x + a, y + alto), (x - a, y + alto)], color)]
    o.append(d.quad([(x - 1.2, y + 1.5), (x + 1.2, y + 1.5), (x + a - 3, y + 7.5),
                     (x - a + 3, y + 7.5)], NEGRO, grad=False))
    return "".join(o)


def pila(d, x, y, w, h, color):
    o = [d.rect(x, y, w, h, color)]
    for i in range(1, 4):
        o.append(d.hline(x, y + h * i / 4, w, shade(color, .82), .9))
    o.append(d.hline(x, y + .8, w, shade(color, 1.3), .9, .8))
    return "".join(o)


def montante(d, x, y, h):
    """Montante de cremallera con brillo especular en el canto."""
    o = [d.rect(x, y, 4, h, NEGRO)]
    o.append(d.rect(x, y, .8, h, shade(NEGRO, 2.1), op=.55, grad=False))
    return "".join(o)


def muro_roble(d, wcm=550, hcm=270):
    """Z2 · muro de coleccion: lama de roble, cremallera negra, barra y baldas."""
    o = []
    n = wcm // 6
    for i in range(n + 1):
        x = i * 6
        c = shade(ROBLE, .93 + .13 * rnd(i * 7 + 3))
        o.append(d.rect(x, 0, 6, hcm, c, grad=False))
        o.append(d.vline(x, 0, hcm, ROBLE_LIN, .9, .55))
        if rnd(i * 13) > .55:
            o.append(d.vline(x + 2.4, 0, hcm, shade(ROBLE, .88), .6, .35))
    o.append(d.caja(24, 16, 250, 26,
                    '<text x="0" y="17" font-family="Archivo,Arial,sans-serif" font-size="16"'
                    f' font-weight="600" letter-spacing="3.2" fill="{NEGRO}">THE MOUNTAIN STUDIO</text>'))
    for x in (20, 130, 240, 350, 460, 530):
        o.append(montante(d, x, 8, hcm - 16))
    o.append(d.rect(20, 108, 222, 4, NEGRO))
    cols = [NEGRO_S, NEGRO_S, ARENA, NEGRO_S, GRIS, NEGRO_S, ARENA, NEGRO_S, GRIS,
            NEGRO_S, NEGRO_S, ARENA, NEGRO_S, GRIS, NEGRO_S, ARENA, NEGRO_S, NEGRO_S,
            GRIS, ARENA, NEGRO_S, NEGRO_S, GRIS, NEGRO_S, ARENA, NEGRO_S, GRIS,
            NEGRO_S, NEGRO_S, ARENA]
    x = 31
    for c in cols:
        if x > 234:
            break
        o.append(prenda(d, x, 110, 74, c))
        x += 7.2
    for y in (74, 122, 170):
        o.append(d.rect(240, y, 292, 4, ROBLE_BAL, stroke=ROBLE_LIN, sw=.5))
        o.append(d.rect(240, y + 4, 292, 2.5, "#7A5C2E", op=.28, grad=False))
    for y, cc in ((74, [NEGRO_S, ARENA, GRIS, NEGRO_S]),
                  (122, [ARENA, NEGRO_S, GRIS, ARENA]),
                  (170, [GRIS, NEGRO_S, ARENA, NEGRO_S])):
        x = 254
        for c in cc:
            o.append(pila(d, x, y - 25, 46, 25, c))
            x += 68
    return "".join(o)


def muro_ventanas(d, wcm=750, hcm=270):
    """Z3 · muro de ventanas: estor crudo, baldas de roble y corporeo."""
    o = [d.rect(0, 0, wcm, hcm, BLANCO, grad=False)]
    o.append(d.rect(190, 45, 370, 90, CRISTAL, grad=False))
    o.append(d.quad([(190, 135), (262, 88), (306, 116), (372, 72), (438, 120),
                     (500, 92), (560, 135)], "#AFC1CB", op=.75, grad=False))
    o.append(d.rect(188, 43, 374, 46, ESTOR, grad=False))
    o.append(d.rect(188, 87, 374, 2.5, shade(ESTOR, .76), grad=False))
    for x in (188, 310, 434, 556):
        o.append(d.rect(x, 41, 6, 98, NEGRO))
    o.append(d.rect(186, 41, 378, 5, NEGRO))
    o.append(d.rect(186, 133, 378, 5, NEGRO))
    o.append(d.caja(592, 60, 145, 100,
                    '<text x="0" y="18" font-family="Archivo,Arial,sans-serif" font-size="19"'
                    f' font-weight="600" letter-spacing="1.2" fill="{NEGRO}">THE</text>'
                    '<text x="0" y="44" font-family="Archivo,Arial,sans-serif" font-size="19"'
                    f' font-weight="600" letter-spacing="1.2" fill="{NEGRO}">MOUNTAIN</text>'
                    '<text x="0" y="70" font-family="Archivo,Arial,sans-serif" font-size="19"'
                    f' font-weight="600" letter-spacing="1.2" fill="{NEGRO}">STUDIO</text>'))
    o.append(d.rect(592, 166, 108, 3, ROBLE_LIN, grad=False))
    for x in (368, 458, 545):
        o.append(montante(d, x, 150, hcm - 158))
    for y in (180, 214):
        o.append(d.rect(362, y, 190, 4, ROBLE_BAL, stroke=ROBLE_LIN, sw=.5))
        o.append(d.rect(362, y + 4, 190, 2.5, "#7A5C2E", op=.25, grad=False))
    for y, cc in ((180, [NEGRO_S, ARENA, GRIS]), (214, [ARENA, GRIS, NEGRO_S])):
        x = 374
        for c in cc:
            o.append(pila(d, x, y - 21, 44, 21, c))
            x += 62
    for x in (30, 120):
        o.append(montante(d, x, 14, hcm - 22))
    o.append(d.rect(30, 108, 94, 4, NEGRO))
    x = 39
    for c in [NEGRO_S, ARENA, NEGRO_S, GRIS, NEGRO_S, ARENA, NEGRO_S, GRIS, NEGRO_S, ARENA, NEGRO_S]:
        o.append(prenda(d, x, 110, 70, c))
        x += 7.2
    return "".join(o)


def muro_izq(d, wcm=550, hcm=270):
    """Z1/Z6 · muro blanco: espejo junto al acceso y mural alpino B/N."""
    o = [d.rect(0, 0, wcm, hcm, BLANCO_S, grad=False)]
    o.append(d.caja(24, 22, 230, 20,
                    '<text x="0" y="12" font-family="Archivo,Arial,sans-serif" font-size="10"'
                    f' letter-spacing="2.4" fill="{NEGRO}">SKI · MOUNTAIN LIFESTYLE</text>'))
    o.append(d.rect(70, 45, 70, 180, "#DDE2E4", stroke=NEGRO, sw=2.4, grad=False))
    o.append(d.quad([(73, 225), (110, 118), (137, 225)], "#C7CED1", op=.85, grad=False))
    o.append(d.rect(210, 16, 300, 240, "#D2CFC9", grad=False))
    o.append(d.quad([(210, 256), (292, 120), (346, 172), (400, 88), (460, 158), (510, 256)],
                    "#6B7074", grad=False))
    o.append(d.quad([(400, 88), (422, 120), (378, 140)], "#F2F1ED", grad=False))
    o.append(d.quad([(292, 120), (310, 148), (272, 160)], "#F2F1ED", grad=False))
    o.append(d.quad([(210, 190), (510, 150), (510, 256), (210, 256)], "#4E5356", op=.22, grad=False))
    o.append(d.rect(210, 16, 300, 240, "none", stroke=NEGRO, sw=1.4, grad=False))
    return "".join(o)


# ------------------------------------------------------------------ escena
def techo(cam):
    g = []
    for i in range(26):
        y0, y1 = RY * i / 26, RY * (i + 1) / 26
        g.append(poly(cam, [(0, y0, RZ), (RX, y0, RZ), (RX, y1, RZ), (0, y1, RZ)],
                      shade(TECHO, 1 - .05 * i / 26)))
    gx = 0.
    while gx <= RX + .01:
        for i in range(0, 26, 2):
            g.append(seg(cam, (gx, RY * i / 26, RZ), (gx, RY * min(i + 2, 26) / 26, RZ),
                         TECHO_LIN, .7, .7))
        gx += .6
    gy = 0.
    while gy <= RY + .01:
        g.append(seg(cam, (0, gy, RZ), (RX, gy, RZ), TECHO_LIN, .7, .7))
        gy += .6
    for py in (1.8, 3.0, 4.2):
        for px in (2.4, 4.8):
            g.append(poly(cam, [(px, py, RZ), (px + 1.2, py, RZ),
                                (px + 1.2, py + .6, RZ), (px, py + .6, RZ)], "#FDFAEF"))
    for cx in (6.85, .65):
        g.append(poly(cam, [(cx - .03, .8, RZ), (cx + .03, .8, RZ),
                            (cx + .03, 4.9, RZ), (cx - .03, 4.9, RZ)], NEGRO))
        for i in range(6):
            fy = 1.05 + i * .74
            g.append(poly(cam, [(cx - .055, fy, RZ), (cx + .055, fy, RZ),
                                (cx + .055, fy + .16, RZ - .13), (cx - .055, fy + .16, RZ - .13)], NEGRO))
    g.append(poly(cam, [(2.6, 4.55, RZ), (5.2, 4.55, RZ), (5.2, 4.61, RZ), (2.6, 4.61, RZ)], NEGRO))
    for i in range(5):
        fx = 2.85 + i * .58
        g.append(poly(cam, [(fx, 4.55, RZ), (fx + .11, 4.55, RZ),
                            (fx + .11, 4.7, RZ - .13), (fx, 4.7, RZ - .13)], NEGRO))
    return "".join(g)


def suelo(cam):
    g = []
    for i in range(30):
        y0, y1 = RY * i / 30, RY * (i + 1) / 30
        g.append(poly(cam, [(0, y0, 0), (RX, y0, 0), (RX, y1, 0), (0, y1, 0)],
                      shade(SUELO, .94 + .07 * i / 30)))
    x = 0.
    k = 0
    while x <= RX + .01:
        for i in range(0, 30, 2):
            g.append(seg(cam, (x, RY * i / 30, 0), (x, RY * min(i + 2, 30) / 30, 0),
                         SUELO_LIN, .7, .45))
        # testas de lama, para que el suelo no lea como un plano liso
        for j in range(1, 6):
            yy = RY * ((j * 7 + k * 3) % 30) / 30
            g.append(seg(cam, (x, yy, 0), (x + .19, yy, 0), SUELO_LIN, .6, .3))
        x += .19
        k += 1
    return "".join(g)


def caida(cam, pfx):
    """Caida de iluminacion de los muros hacia el zocalo."""
    o = []
    for (a, b) in (((RX, RY, 1.35), (RX, 0, 0)), ((0, RY, 1.35), (0, 0, 0)),
                   ((0, RY, 1.35), (RX, RY, 0))):
        o.append(poly(cam, [(a[0], a[1], a[2]), (b[0], b[1], a[2]),
                            (b[0], b[1], 0), (a[0], a[1], 0)], f"url(#{pfx}cd)"))
    return "".join(o)


def muros(cam, pfx="", detalle=True):
    g = [muro_roble(Persp(cam, (RX, RY, RZ), (0, -1, 0), (0, 0, -1), pfx, detalle)),
         muro_ventanas(Persp(cam, (0, RY, RZ), (1, 0, 0), (0, 0, -1), pfx, detalle)),
         muro_izq(Persp(cam, (0, 0, RZ), (0, 1, 0), (0, 0, -1), pfx, detalle))]
    n = 26
    for i in range(n):
        ya, yb = RY * i / n, RY * (i + 1) / n
        g.append(poly(cam, [(RX, ya, 0), (RX, yb, 0), (RX, yb, .08), (RX, ya, .08)], NEGRO))
        g.append(poly(cam, [(0, ya, 0), (0, yb, 0), (0, yb, .08), (0, ya, .08)], NEGRO))
        xa, xb = RX * i / n, RX * (i + 1) / n
        g.append(poly(cam, [(xa, RY, 0), (xb, RY, 0), (xb, RY, .08), (xa, RY, .08)], NEGRO))
    return "".join(g)


def telesilla(cam, x0, y0, pfx=None, largo=1.35):
    """Silla de telesilla apoyada contra el muro de ventanas, bajo el corporeo."""
    g = [box(cam, x0 + largo / 2 - .03, y0 + .33, 1.08, .06, .06, 1.24,
             "#6A7175", "#565D61", "#5F676B", pfx),
         box(cam, x0 + largo / 2 - .22, y0 + .33, 2.26, .44, .06, .06,
             "#6A7175", "#565D61", "#5F676B", pfx)]
    for sx in (x0 + .04, x0 + largo - .09):
        g.append(box(cam, sx, y0 + .06, 0, .05, .34, .46, "#6A7175", "#565D61", "#5F676B", pfx))
    for i in range(6):
        g.append(box(cam, x0 + .04 + i * (largo - .08) / 6, y0 + .38, .56,
                     (largo - .08) / 6 - .05, .06, .54, PIZARRA,
                     shade(PIZARRA, .84), shade(PIZARRA, .94), pfx))
    g.append(box(cam, x0, y0 + .38, .50, largo, .07, .06,
                 shade(PIZARRA, .78), shade(PIZARRA, .68), shade(PIZARRA, .76), pfx))
    g.append(box(cam, x0, y0, .44, largo, .42, .06,
                 shade(PIZARRA, 1.2), shade(PIZARRA, .92), shade(PIZARRA, 1.08), pfx))
    return "".join(g)


TELE_X, TELE_Y = 1.95, 5.02   # bajo la ventana, contra el muro de ventanas


def mobiliario(cam, pfx=None, detalle=True):
    g = []
    g.append(telesilla(cam, TELE_X, TELE_Y, pfx))
    for lx in (2.60, 4.84):
        for ly in (2.30, 3.04):
            g.append(box(cam, lx, ly, 0, .05, .05, .74, NEGRO, NEGRO_S, NEGRO, pfx))
    g.append(box(cam, 2.60, 2.30, .70, 2.29, .79, .04, NEGRO, NEGRO_S, NEGRO, pfx))
    g.append(box(cam, 2.5, 2.2, .74, 2.4, .9, .06, ROBLE, shade(ROBLE, .78), shade(ROBLE, .88), pfx))
    if detalle:
        for i, c in enumerate((NEGRO_S, ARENA, GRIS, NEGRO_S)):
            g.append(box(cam, 2.72 + i * .58, 2.52, .8, .42, .3, .08, c,
                         shade(c, .82), shade(c, .9), pfx))
    g.append(box(cam, 1.15, 3.45, 0, 1.2, .45, .4, ROBLE, shade(ROBLE, .78), shade(ROBLE, .88), pfx))
    if detalle:
        g.append(box(cam, 1.46, 3.57, .4, .5, .24, .3, NEGRO_S,
                     shade(NEGRO_S, .8), shade(NEGRO_S, .9), pfx))
    g.append(box(cam, .28, .78, 0, .42, 1.1, .44, ROBLE, shade(ROBLE, .78), shade(ROBLE, .88), pfx))
    return "".join(g)


def ao(cam, pfx):
    """Oclusion ambiental en el encuentro de muro y suelo."""
    o = []
    n = 22
    for i in range(n):
        ya, yb = RY * i / n, RY * (i + 1) / n
        o.append(poly(cam, [(RX, ya, .001), (RX, yb, .001), (RX - .34, yb, .001),
                            (RX - .34, ya, .001)], "#413A2A", op=.19))
        o.append(poly(cam, [(0, ya, .001), (0, yb, .001), (.34, yb, .001), (.34, ya, .001)],
                      "#413A2A", op=.19))
        xa, xb = RX * i / n, RX * (i + 1) / n
        o.append(poly(cam, [(xa, RY, .001), (xb, RY, .001), (xb, RY - .34, .001),
                            (xa, RY - .34, .001)], "#413A2A", op=.19))
    return f'<g filter="url(#{pfx}ba)">{"".join(o)}</g>'


def sombras(cam, pfx):
    """Sombras de contacto bajo el mobiliario."""
    s = [elipse(cam, 3.7, 2.75, 1.5, .62, "#33301F", .40),
         elipse(cam, 1.75, 3.68, .82, .34, "#33301F", .40),
         elipse(cam, .52, 1.35, .40, .62, "#33301F", .34),
         elipse(cam, TELE_X + .68, TELE_Y + .20, .84, .30, "#33301F", .40)]
    return f'<g filter="url(#{pfx}bs)">{"".join(s)}</g>'


def luz(cam, pfx):
    """Pozos de luz, haces volumetricos y entrada de luz natural."""
    g = []
    for (px, py, rx, ry, op) in ((6.68, 1.75, .72, .42, .50), (6.68, 3.25, .72, .42, .50),
                                 (6.68, 4.55, .72, .42, .42), (1.00, 2.55, .72, .42, .38),
                                 (3.90, 4.95, 1.00, .40, .44)):
        g.append(elipse(cam, px, py, rx, ry, f"url(#{pfx}pz)", op))
    conos = []
    for i in range(5):
        fy = 1.42 + i * .74
        conos.append(poly(cam, [(6.79, fy, RZ - .13), (6.91, fy, RZ - .13),
                                (7.35, fy + .55, 0), (6.15, fy + .55, 0)], f"url(#{pfx}hz)", op=.5))
    for i in range(4):
        fx = 2.96 + i * .58
        conos.append(poly(cam, [(fx, 4.60, RZ - .13), (fx + .11, 4.60, RZ - .13),
                                (fx + .60, 5.15, 0), (fx - .55, 5.15, 0)], f"url(#{pfx}hz)", op=.42))
    g.append(f'<g style="mix-blend-mode:screen">{"".join(conos)}</g>')
    # luz natural entrante desde la ventana
    g.append(poly(cam, [(2.0, 5.42, 1.30), (5.5, 5.42, 1.30), (5.9, 4.15, 0), (1.6, 4.15, 0)],
                  f"url(#{pfx}vn)", op=.16))
    return "".join(g)


def reflejos(cam, pfx):
    e = Espejo(cam)
    cuerpo = muros(e, pfx + "r", detalle=False) + mobiliario(e, None, detalle=False)
    return (f'<g mask="url(#{pfx}mr)" opacity=".24" filter="url(#{pfx}br)">{cuerpo}</g>')


def defs(pfx):
    d = [f'<linearGradient id="{pfx}{k}" x1="0" y1="0" x2="0" y2="1">'
         f'<stop offset="0" stop-color="{shade(c,1.14)}"/>'
         f'<stop offset="1" stop-color="{shade(c,.84)}"/></linearGradient>'
         for c, k in TELAS.items()]
    d.append(f'<radialGradient id="{pfx}pz"><stop offset="0" stop-color="#FFF2D8" stop-opacity=".95"/>'
             f'<stop offset="1" stop-color="#FFF2D8" stop-opacity="0"/></radialGradient>')
    d.append(f'<linearGradient id="{pfx}hz" x1="0" y1="0" x2="0" y2="1">'
             f'<stop offset="0" stop-color="#FFF0D2" stop-opacity=".42"/>'
             f'<stop offset="1" stop-color="#FFF0D2" stop-opacity="0"/></linearGradient>')
    d.append(f'<linearGradient id="{pfx}vn" x1="0" y1="0" x2="0" y2="1">'
             f'<stop offset="0" stop-color="#EAF2F6" stop-opacity=".5"/>'
             f'<stop offset="1" stop-color="#EAF2F6" stop-opacity="0"/></linearGradient>')
    d.append(f'<linearGradient id="{pfx}cd" x1="0" y1="0" x2="0" y2="1">'
             f'<stop offset="0" stop-color="#3A3427" stop-opacity="0"/>'
             f'<stop offset="1" stop-color="#3A3427" stop-opacity=".16"/></linearGradient>')
    d.append(f'<radialGradient id="{pfx}vg" cx=".5" cy=".48" r=".72">'
             f'<stop offset=".55" stop-color="#000" stop-opacity="0"/>'
             f'<stop offset="1" stop-color="#241E14" stop-opacity=".30"/></radialGradient>')
    d.append(f'<linearGradient id="{pfx}mrg" x1="0" y1="{H*.55}" x2="0" y2="{H}"'
             f' gradientUnits="userSpaceOnUse">'
             f'<stop offset="0" stop-color="#fff" stop-opacity="1"/>'
             f'<stop offset=".55" stop-color="#fff" stop-opacity=".55"/>'
             f'<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>')
    d.append(f'<mask id="{pfx}mr"><rect width="{W}" height="{H}" fill="url(#{pfx}mrg)"/></mask>')
    d.append(f'<filter id="{pfx}br"><feGaussianBlur stdDeviation="2.6"/></filter>')
    d.append(f'<filter id="{pfx}bs"><feGaussianBlur stdDeviation="8"/></filter>')
    d.append(f'<filter id="{pfx}ba"><feGaussianBlur stdDeviation="7"/></filter>')
    d.append(f'<filter id="{pfx}gr"><feTurbulence type="fractalNoise" baseFrequency=".85"'
             f' numOctaves="3" stitchTiles="stitch"/>'
             f'<feColorMatrix type="saturate" values="0"/></filter>')
    return "<defs>" + "".join(d) + "</defs>"


def vista(cam, titulo, pfx="v"):
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{titulo}" '
            f'xmlns="http://www.w3.org/2000/svg">'
            f'{defs(pfx)}'
            f'<rect width="{W}" height="{H}" fill="{BLANCO_S}"/>'
            f'{techo(cam)}{suelo(cam)}{reflejos(cam, pfx)}{ao(cam, pfx)}{muros(cam, pfx)}'
            f'{caida(cam, pfx)}{luz(cam, pfx)}{sombras(cam, pfx)}{mobiliario(cam, pfx)}'
            f'<rect width="{W}" height="{H}" fill="url(#{pfx}vg)"/>'
            f'<rect width="{W}" height="{H}" filter="url(#{pfx}gr)" opacity=".055"'
            f' style="mix-blend-mode:overlay"/>'
            f'<rect width="{W}" height="{H}" fill="none" stroke="#00000014" stroke-width="2"/>'
            f'</svg>')


# ---------------------------------------------------------------- alzados
def alzado(fn, wcm, hcm, titulo, cotas, k=1.5):
    ox, oy = 74, 40
    w, h = wcm * k + 285, hcm * k + 96
    d = Plano(k)
    o = [f'<svg viewBox="0 0 {w:.0f} {h:.0f}" role="img" aria-label="{titulo}" '
         f'xmlns="http://www.w3.org/2000/svg">',
         f'<g transform="translate({ox},{oy})">{fn(d)}', d.rect(0, hcm - 8, wcm, 8, NEGRO), '</g>',
         f'<rect x="{ox}" y="{oy}" width="{wcm*k:.1f}" height="{hcm*k:.1f}" fill="none"'
         f' stroke="{NEGRO}" stroke-width="1.2"/>']
    yb = oy + hcm * k + 30
    o.append(f'<line x1="{ox}" y1="{yb}" x2="{ox+wcm*k:.1f}" y2="{yb}" stroke="#8A867C" stroke-width="1"/>')
    for xx in (ox, ox + wcm * k):
        o.append(f'<line x1="{xx:.1f}" y1="{yb-5}" x2="{xx:.1f}" y2="{yb+5}" stroke="#8A867C" stroke-width="1"/>')
    o.append(f'<text x="{ox+wcm*k/2:.1f}" y="{yb-9}" text-anchor="middle"'
             f' font-family="IBM Plex Mono,monospace" font-size="13" fill="#6D706B">{wcm/100:.2f} m</text>')
    xb = ox - 32
    o.append(f'<line x1="{xb}" y1="{oy}" x2="{xb}" y2="{oy+hcm*k:.1f}" stroke="#8A867C" stroke-width="1"/>')
    for yy in (oy, oy + hcm * k):
        o.append(f'<line x1="{xb-5}" y1="{yy:.1f}" x2="{xb+5}" y2="{yy:.1f}" stroke="#8A867C" stroke-width="1"/>')
    o.append(f'<text x="{xb-10}" y="{oy+hcm*k/2:.1f}" text-anchor="middle" font-family="IBM Plex Mono,monospace"'
             f' font-size="13" fill="#6D706B" transform="rotate(-90 {xb-10} {oy+hcm*k/2:.1f})">{hcm/100:.2f} m</text>')
    for z, txt in cotas:
        yy = oy + (hcm - z) * k
        o.append(f'<line x1="{ox+wcm*k+8:.1f}" y1="{yy:.1f}" x2="{ox+wcm*k+52:.1f}" y2="{yy:.1f}"'
                 f' stroke="#A9762F" stroke-width="1" stroke-dasharray="3 3"/>')
        o.append(f'<text x="{ox+wcm*k+58:.1f}" y="{yy+4:.1f}" font-family="IBM Plex Mono,monospace"'
                 f' font-size="12" fill="#A9762F">{txt}</text>')
    o.append("</svg>")
    return "".join(o)


if __name__ == "__main__":
    out = "/tmp/claude-0/-home-user-1273/77d481d3-946f-5a39-b019-1ed6f8baa407/scratchpad/"
    for nombre, cam, tit in (
        ("vistaA", Cam((3.55, -1.75, 1.58), (3.55, 5.5)), "Vista general desde el acceso"),
        ("vistaB", Cam((1.45, 1.15, 1.55), (7.5, 3.15)), "Muro de coleccion en roble"),
        ("vistaC", Cam((5.95, .55, 1.55), (4.25, 5.5)), "Muro de ventanas con la silla de telesilla"),
    ):
        svg = vista(cam, tit, pfx=nombre)
        open(out + nombre + ".svg", "w").write(svg)
        print(nombre, len(svg) // 1024, "KB")
    open(out + "alzadoZ2.svg", "w").write(alzado(
        muro_roble, 550, 270, "Alzado del muro de coleccion Z2",
        [(240, "+2,40 rotulo"), (196, "+1,96 balda alta"), (160, "+1,60 barra"),
         (148, "+1,48 balda media"), (100, "+1,00 balda baja")]))
    open(out + "alzadoZ3.svg", "w").write(alzado(
        muro_ventanas, 750, 270, "Alzado del muro de ventanas Z3",
        [(229, "+2,29 dintel"), (132, "+1,32 antepecho"), (90, "+0,90 balda"),
         (56, "+0,56 balda baja")], k=1.15))
    print("alzados ok")
