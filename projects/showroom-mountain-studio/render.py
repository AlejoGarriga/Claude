"""Vistas del showroom TMS (escenario B).

Cada elemento de los muros se proyecta como geometria exacta sobre el plano
del muro, de modo que las vistas oblicuas no acumulan error. El mismo codigo
de autoria de muros sirve para la perspectiva y para los alzados acotados.
"""
import math

W, H, F = 1200, 740, 820

ROBLE     = "#C9A469"
ROBLE_LIN = "#A9803F"
ROBLE_OSC = "#B08B52"
ROBLE_BAL = "#BE9558"
BLANCO    = "#EFEDE7"
BLANCO_S  = "#E7E4DD"
NEGRO     = "#1E2022"
NEGRO_S   = "#2A2D30"
SUELO     = "#CEC7BA"
SUELO_LIN = "#BAB1A2"
TECHO     = "#F4F3EF"
TECHO_LIN = "#DEDBD4"
CRISTAL   = "#C6D5DD"
ESTOR     = "#E6E0D2"
ARENA     = "#C6B79C"
GRIS      = "#8B8F90"
PIZARRA   = "#3C4144"


def shade(c, k):
    r, g, b = int(c[1:3], 16), int(c[3:5], 16), int(c[5:7], 16)
    f = lambda v: max(0, min(255, int(v * k)))
    return f"#{f(r):02X}{f(g):02X}{f(b):02X}"


def fmt(v):
    return f"{v:.1f}"


class Cam:
    def __init__(self, pos, target, f=F, w=W, h=H, horizon=0.52):
        self.p, self.f, self.w, self.h = pos, f, w, h
        yaw = math.atan2(target[0] - pos[0], target[1] - pos[1])
        self.fw = (math.sin(yaw), math.cos(yaw))
        self.rt = (math.cos(yaw), -math.sin(yaw))
        self.cy = h * horizon

    def depth(self, p):
        return (p[0] - self.p[0]) * self.fw[0] + (p[1] - self.p[1]) * self.fw[1]

    def proj(self, p):
        dx, dy, dz = p[0] - self.p[0], p[1] - self.p[1], p[2] - self.p[2]
        d = max(dx * self.fw[0] + dy * self.fw[1], 0.05)
        lat = dx * self.rt[0] + dy * self.rt[1]
        return (self.w / 2 + self.f * lat / d, self.cy - self.f * dz / d)


def poly(cam, pts, fill, stroke=None, sw=1.0, op=1.0, minz=0.45):
    if any(cam.depth(p) < minz for p in pts):
        return ""
    s = " ".join(f"{fmt(x)},{fmt(y)}" for x, y in (cam.proj(p) for p in pts))
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ' stroke="none"'
    o = f' opacity="{op}"' if op != 1 else ""
    return f'<polygon points="{s}" fill="{fill}"{st}{o}/>'


def seg(cam, a, b, color, sw=1.0, op=1.0, minz=0.45):
    if cam.depth(a) < minz or cam.depth(b) < minz:
        return ""
    (x1, y1), (x2, y2) = cam.proj(a), cam.proj(b)
    o = f' opacity="{op}"' if op != 1 else ""
    return (f'<line x1="{fmt(x1)}" y1="{fmt(y1)}" x2="{fmt(x2)}" y2="{fmt(y2)}"'
            f' stroke="{color}" stroke-width="{sw}"{o}/>')


def box(cam, x0, y0, z0, dx, dy, dz, top, side, front):
    caras = [(y0 + dy / 2, [(x0, y0, z0 + dz), (x0 + dx, y0, z0 + dz),
                            (x0 + dx, y0 + dy, z0 + dz), (x0, y0 + dy, z0 + dz)], top),
             (y0, [(x0, y0, z0), (x0 + dx, y0, z0), (x0 + dx, y0, z0 + dz), (x0, y0, z0 + dz)], front)]
    lado = x0 if cam.p[0] < x0 else x0 + dx
    caras.append((y0 + dy / 2, [(lado, y0, z0), (lado, y0 + dy, z0),
                                (lado, y0 + dy, z0 + dz), (lado, y0, z0 + dz)], side))
    caras.sort(key=lambda f: -f[0])
    return "".join(poly(cam, f[1], f[2], stroke=shade(f[2], .82), sw=.6) for f in caras)


# ---------------------------------------------------------------- pintores
class Persp:
    """Dibuja contenido autorado en cm sobre un plano de muro, en perspectiva exacta."""

    def __init__(self, cam, origin, rvec, uvec):
        self.cam, self.o, self.r, self.u = cam, origin, rvec, uvec

    def P(self, lx, ly):
        return (self.o[0] + self.r[0] * lx / 100 + self.u[0] * ly / 100,
                self.o[1] + self.r[1] * lx / 100 + self.u[1] * ly / 100,
                self.o[2] + self.r[2] * lx / 100 + self.u[2] * ly / 100)

    def quad(self, pts, fill, stroke=None, sw=.6, op=1):
        return poly(self.cam, [self.P(x, y) for x, y in pts], fill, stroke, sw, op)

    def rect(self, x, y, w, h, fill, stroke=None, sw=.6, op=1):
        return self.quad([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill, stroke, sw, op)

    def hline(self, x, y, w, color, sw=1, op=1):
        return seg(self.cam, self.P(x, y), self.P(x + w, y), color, sw, op)

    def vline(self, x, y, h, color, sw=1, op=1):
        return seg(self.cam, self.P(x, y), self.P(x, y + h), color, sw, op)

    def caja(self, x, y, w, h, inner):
        """Contenido vectorial (texto) encajado en un rectangulo local de w x h."""
        tl, tr, bl = self.P(x, y), self.P(x + w, y), self.P(x, y + h)
        if min(self.cam.depth(tl), self.cam.depth(tr), self.cam.depth(bl)) < .5:
            return ""
        (ox, oy) = self.cam.proj(tl); (rx, ry) = self.cam.proj(tr); (bx, by) = self.cam.proj(bl)
        a, b = (rx - ox) / w, (ry - oy) / w
        c, d = (bx - ox) / h, (by - oy) / h
        return (f'<g transform="matrix({a:.5f},{b:.5f},{c:.5f},{d:.5f},{fmt(ox)},{fmt(oy)})">'
                f'{inner}</g>')


class Plano:
    """El mismo contenido, dibujado de frente para los alzados."""

    def __init__(self, k=1.0):
        self.k = k

    def quad(self, pts, fill, stroke=None, sw=.6, op=1):
        s = " ".join(f"{x*self.k:.1f},{y*self.k:.1f}" for x, y in pts)
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ' stroke="none"'
        o = f' opacity="{op}"' if op != 1 else ""
        return f'<polygon points="{s}" fill="{fill}"{st}{o}/>'

    def rect(self, x, y, w, h, fill, stroke=None, sw=.6, op=1):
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
    o = [d.quad([(x - a + 2, y + 7), (x + a - 2, y + 7), (x + a, y + alto), (x - a, y + alto)],
                color)]
    o.append(d.quad([(x - 1.2, y + 1.5), (x + 1.2, y + 1.5), (x + a - 3, y + 7.5),
                     (x - a + 3, y + 7.5)], NEGRO))
    return "".join(o)


def pila(d, x, y, w, h, color):
    o = [d.rect(x, y, w, h, color)]
    for i in range(1, 4):
        o.append(d.hline(x, y + h * i / 4, w, shade(color, .84), .9))
    return "".join(o)


def muro_roble(d, wcm=550, hcm=270):
    """Z2 · muro de coleccion: lama de roble, cremallera negra, barra y baldas."""
    o = [d.rect(0, 0, wcm, hcm, ROBLE)]
    for x in range(0, wcm + 1, 6):
        o.append(d.vline(x, 0, hcm, ROBLE_LIN, .7, .5))
    for x in range(0, wcm + 1, 24):
        o.append(d.vline(x, 0, hcm, ROBLE_OSC, 1.3, .5))
    o.append(d.caja(24, 16, 250, 26,
                    '<text x="0" y="17" font-family="Archivo,Arial,sans-serif" font-size="16"'
                    f' font-weight="600" letter-spacing="3.2" fill="{NEGRO}">THE MOUNTAIN STUDIO</text>'))
    for x in (20, 130, 240, 350, 460, 530):
        o.append(d.rect(x, 8, 4, hcm - 16, NEGRO))
    # barra de colgar a 1,60 m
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
    for y, cc in ((74, [NEGRO_S, ARENA, GRIS, NEGRO_S]),
                  (122, [ARENA, NEGRO_S, GRIS, ARENA]),
                  (170, [GRIS, NEGRO_S, ARENA, NEGRO_S])):
        x = 254
        for c in cc:
            o.append(pila(d, x, y - 25, 46, 25, c))
            x += 68
    return "".join(o)


def muro_ventanas(d, wcm=750, hcm=270):
    """Z3 · muro de ventanas: estor crudo, baldas de roble y corporeo de marca."""
    o = [d.rect(0, 0, wcm, hcm, BLANCO)]
    o.append(d.rect(190, 45, 370, 90, CRISTAL))
    o.append(d.quad([(190, 135), (262, 88), (306, 116), (372, 72), (438, 120),
                     (500, 92), (560, 135)], "#AFC1CB", op=.8))
    o.append(d.rect(188, 43, 374, 46, ESTOR))
    o.append(d.rect(188, 87, 374, 2.5, shade(ESTOR, .78)))
    for x in (188, 310, 434, 556):
        o.append(d.rect(x, 41, 6, 98, NEGRO))
    o.append(d.rect(186, 41, 378, 5, NEGRO))
    o.append(d.rect(186, 133, 378, 5, NEGRO))
    # corporeo de 140 cm sobre el pano ciego
    o.append(d.caja(592, 60, 145, 100,
                    '<text x="0" y="18" font-family="Archivo,Arial,sans-serif" font-size="19"'
                    f' font-weight="600" letter-spacing="1.2" fill="{NEGRO}">THE</text>'
                    '<text x="0" y="44" font-family="Archivo,Arial,sans-serif" font-size="19"'
                    f' font-weight="600" letter-spacing="1.2" fill="{NEGRO}">MOUNTAIN</text>'
                    '<text x="0" y="70" font-family="Archivo,Arial,sans-serif" font-size="19"'
                    f' font-weight="600" letter-spacing="1.2" fill="{NEGRO}">STUDIO</text>'))
    o.append(d.rect(592, 166, 108, 3, ROBLE_LIN))
    # bajo ventana
    for x in (210, 330, 450, 545):
        o.append(d.rect(x, 150, 4, hcm - 158, NEGRO))
    for y in (180, 214):
        o.append(d.rect(200, y, 352, 4, ROBLE_BAL, stroke=ROBLE_LIN, sw=.5))
    for y, cc in ((180, [NEGRO_S, ARENA, GRIS, NEGRO_S, ARENA]),
                  (214, [ARENA, GRIS, NEGRO_S, ARENA, GRIS])):
        x = 212
        for c in cc:
            o.append(pila(d, x, y - 21, 44, 21, c))
            x += 68
    # pano ciego izquierdo con barra corta
    for x in (30, 120):
        o.append(d.rect(x, 14, 4, hcm - 22, NEGRO))
    o.append(d.rect(30, 108, 94, 4, NEGRO))
    x = 39
    for c in [NEGRO_S, ARENA, NEGRO_S, GRIS, NEGRO_S, ARENA, NEGRO_S, GRIS, NEGRO_S, ARENA, NEGRO_S]:
        o.append(prenda(d, x, 110, 70, c))
        x += 7.2
    return "".join(o)


def muro_izq(d, wcm=550, hcm=270):
    """Z1/Z6 · muro blanco: espejo junto al acceso y mural alpino B/N."""
    o = [d.rect(0, 0, wcm, hcm, BLANCO_S)]
    o.append(d.caja(24, 22, 230, 20,
                    '<text x="0" y="12" font-family="Archivo,Arial,sans-serif" font-size="10"'
                    f' letter-spacing="2.4" fill="{NEGRO}">SKI · MOUNTAIN LIFESTYLE</text>'))
    o.append(d.rect(70, 45, 70, 180, "#DFE3E4", stroke=NEGRO, sw=2.4))
    o.append(d.quad([(73, 225), (110, 120), (137, 225)], "#CBD1D3", op=.85))
    o.append(d.rect(210, 16, 300, 240, "#D5D2CC"))
    o.append(d.quad([(210, 256), (292, 120), (346, 172), (400, 88), (460, 158), (510, 256)], "#6B7074"))
    o.append(d.quad([(400, 88), (422, 120), (378, 140)], "#F2F1ED"))
    o.append(d.quad([(292, 120), (310, 148), (272, 160)], "#F2F1ED"))
    o.append(d.rect(210, 16, 300, 240, "none", stroke=NEGRO, sw=1.4))
    return "".join(o)


# ------------------------------------------------------------------ escena
RX, RY, RZ = 7.5, 5.5, 2.7


def escena(cam):
    g = []
    # suelo
    for i in range(26):
        y0, y1 = RY * i / 26, RY * (i + 1) / 26
        g.append(poly(cam, [(0, y0, 0), (RX, y0, 0), (RX, y1, 0), (0, y1, 0)],
                      shade(SUELO, .95 + .05 * i / 26)))
    x = 0.0
    while x <= RX + .01:
        for i in range(0, 26, 2):
            g.append(seg(cam, (x, RY * i / 26, 0), (x, RY * min(i + 2, 26) / 26, 0),
                         SUELO_LIN, .7, .5))
        x += 0.19
    # techo
    for i in range(26):
        y0, y1 = RY * i / 26, RY * (i + 1) / 26
        g.append(poly(cam, [(0, y0, RZ), (RX, y0, RZ), (RX, y1, RZ), (0, y1, RZ)], TECHO))
    gx = 0.0
    while gx <= RX + .01:
        for i in range(0, 26, 2):
            g.append(seg(cam, (gx, RY * i / 26, RZ), (gx, RY * min(i + 2, 26) / 26, RZ),
                         TECHO_LIN, .7, .75))
        gx += 0.6
    gy = 0.0
    while gy <= RY + .01:
        g.append(seg(cam, (0, gy, RZ), (RX, gy, RZ), TECHO_LIN, .7, .75))
        gy += 0.6
    for py in (1.8, 3.0, 4.2):
        for px in (2.4, 4.8):
            g.append(poly(cam, [(px, py, RZ), (px + 1.2, py, RZ),
                                (px + 1.2, py + .6, RZ), (px, py + .6, RZ)], "#FBF8EC"))
    # carriles y proyectores
    for cx in (6.85, 0.65):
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

    # muros
    g.append(muro_roble(Persp(cam, (RX, RY, RZ), (0, -1, 0), (0, 0, -1))))
    g.append(muro_ventanas(Persp(cam, (0, RY, RZ), (1, 0, 0), (0, 0, -1))))
    g.append(muro_izq(Persp(cam, (0, 0, RZ), (0, 1, 0), (0, 0, -1))))

    # zocalo continuo
    n = 26
    for i in range(n):
        ya, yb = RY * i / n, RY * (i + 1) / n
        g.append(poly(cam, [(RX, ya, 0), (RX, yb, 0), (RX, yb, .08), (RX, ya, .08)], NEGRO))
        g.append(poly(cam, [(0, ya, 0), (0, yb, 0), (0, yb, .08), (0, ya, .08)], NEGRO))
        xa, xb = RX * i / n, RX * (i + 1) / n
        g.append(poly(cam, [(xa, RY, 0), (xb, RY, 0), (xb, RY, .08), (xa, RY, .08)], NEGRO))

    # pozos de luz
    for (px, py, rx, ry) in ((6.55, 1.9, .8, .5), (6.55, 3.5, .8, .5),
                             (1.05, 2.6, .8, .5), (3.9, 4.75, 1.0, .45)):
        pts = [(px + rx * math.cos(t), py + ry * math.sin(t), 0)
               for t in [i * math.pi / 9 for i in range(18)]]
        g.append(poly(cam, pts, "#FFF4DF", op=.32))

    # mobiliario, de lejos a cerca
    tx, ty = .48, 4.30
    g.append(box(cam, tx + .68, ty + .18, 1.15, .05, .05, 1.55, "#6A7175", "#565D61", "#5F676B"))
    for sx in (tx + .04, tx + 1.26):
        g.append(box(cam, sx, ty + .06, 0, .05, .34, .46, "#6A7175", "#565D61", "#5F676B"))
    for i in range(6):
        g.append(box(cam, tx + .04 + i * .225, ty + .38, .56, .17, .06, .54,
                     PIZARRA, shade(PIZARRA, .84), shade(PIZARRA, .94)))
    g.append(box(cam, tx, ty + .38, .50, 1.35, .07, .06,
                 shade(PIZARRA, .8), shade(PIZARRA, .7), shade(PIZARRA, .78)))
    g.append(box(cam, tx, ty, .44, 1.35, .42, .06,
                 shade(PIZARRA, 1.18), shade(PIZARRA, .92), shade(PIZARRA, 1.06)))
    g.append(poly(cam, [(2.4, 2.05, .002), (5.0, 2.05, .002), (5.0, 3.25, .002), (2.4, 3.25, .002)],
                  "#B7AE9F", op=.4))
    for lx in (2.60, 4.84):
        for ly in (2.30, 3.04):
            g.append(box(cam, lx, ly, 0, .05, .05, .74, NEGRO, NEGRO_S, NEGRO))
    g.append(box(cam, 2.60, 2.30, .70, 2.29, .79, .04, NEGRO, NEGRO_S, NEGRO))
    g.append(box(cam, 2.5, 2.2, .74, 2.4, .9, .06, ROBLE, shade(ROBLE, .8), shade(ROBLE, .88)))
    for i, c in enumerate((NEGRO_S, ARENA, GRIS, NEGRO_S)):
        g.append(box(cam, 2.72 + i * .58, 2.52, .8, .42, .3, .08, c, shade(c, .82), shade(c, .9)))
    g.append(box(cam, 5.35, 3.15, 0, 1.2, .45, .4, ROBLE, shade(ROBLE, .8), shade(ROBLE, .88)))
    g.append(box(cam, 5.66, 3.27, .4, .5, .24, .3, NEGRO_S, shade(NEGRO_S, .8), shade(NEGRO_S, .9)))
    g.append(box(cam, .28, .78, 0, .42, 1.1, .44, ROBLE, shade(ROBLE, .8), shade(ROBLE, .88)))
    return "".join(g)


def vista(cam, titulo):
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{titulo}" '
            f'xmlns="http://www.w3.org/2000/svg">'
            f'<rect width="{W}" height="{H}" fill="{BLANCO_S}"/>'
            f'{escena(cam)}'
            f'<rect width="{W}" height="{H}" fill="none" stroke="#00000014" stroke-width="2"/>'
            f'</svg>')


# ---------------------------------------------------------------- alzados
def alzado(fn, wcm, hcm, titulo, cotas, k=1.5):
    ox, oy = 74, 40
    w = wcm * k + 285
    h = hcm * k + 96
    d = Plano(k)
    o = [f'<svg viewBox="0 0 {w:.0f} {h:.0f}" role="img" aria-label="{titulo}" '
         f'xmlns="http://www.w3.org/2000/svg">',
         f'<g transform="translate({ox},{oy})">{fn(d)}',
         d.rect(0, hcm - 8, wcm, 8, NEGRO),
         f'</g>',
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
        ("vistaC", Cam((5.95, 0.55, 1.55), (4.25, 5.5)), "Muro de ventanas y mesa de presentacion"),
    ):
        svg = vista(cam, tit)
        open(out + nombre + ".svg", "w").write(svg)
        print(nombre, len(svg) // 1024, "KB")
    open(out + "alzadoZ2.svg", "w").write(alzado(
        muro_roble, 550, 270, "Alzado del muro de coleccion Z2",
        [(240, "+2,40 rotulo"), (196, "+1,96 balda alta"), (160, "+1,60 barra"),
         (148, "+1,48 balda media"), (100, "+1,00 balda baja")]))
    open(out + "alzadoZ3.svg", "w").write(alzado(
        muro_ventanas, 750, 270, "Alzado del muro de ventanas Z3",
        [(229, "+2,29 dintel"), (132, "+1,32 antepecho"), (90, "+0,90 balda"), (56, "+0,56 balda baja")],
        k=1.15))
    print("alzados ok")
