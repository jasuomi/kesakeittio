"""Kesäkeittiö VE2A - liitosdetaljit, A3-arkit 5-7 (mallitila = A3-arkki 1:10, mitat mm).

python skriptit/build_detaljit.py
  -> kesakeittio_VE2/kesakeittio_VE2A_arkki5_liitokset_kannake_1-10.dxf
     kesakeittio_VE2/kesakeittio_VE2A_arkki6_liitokset_vasat_1-10.dxf
     kesakeittio_VE2/kesakeittio_VE2A_arkki7_liitokset_lattia_lasit_1-10.dxf

Geometria ja mitoitusvoimat tulevat skriptistä statiikka.py (sama origo ja korot kuin muissa arkeissa).
Detaljit 1:10 (k = 1) tai 1:5 (k = 2). Teräsosat S355 kuumasinkitty, pultit 8.8 HDG, ellei toisin mainita.
"""
import math
import os
import sys

import ezdxf
from ezdxf import bbox
from ezdxf.enums import TextEntityAlignment as TA

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import statiikka as st  # noqa: E402

OUT_DIR = os.path.join(ROOT, "kesakeittio_VE2")
OUT = os.path.join(OUT_DIR, "kesakeittio_VE2A_arkki{}_{}_1-10.dxf")
SHEET_NAMES = {5: "liitokset_kannake", 6: "liitokset_vasat", 7: "liitokset_lattia_lasit"}
N_SHEETS = 7
SCALE = 10
PAGE_W, PAGE_H = 420 * SCALE, 297 * SCALE
TH, TH_T, TH_SHEET = 2.5 * SCALE, 3.5 * SCALE, 5 * SCALE
PVM = "12.12.2026"

# ---------------------------------------------------------------- geometria ja voimat
RAP, T = st.mitoita("VE2", st.O("sk"))
PAL = st.PALKKI                                  # GL30c 90x225
PB, PH = PAL.b, PAL.h
P = st.P                                         # pilari 115
COS, TAN = st.COS, st.TAN
LOG_T = st.O("t_hirsi")                          # 150 (mitattu 11.12.)
LOG_H = 112                                      # hirsikerroksen korkeus (oletus, mitataan)
TOP_PU1 = st.beam_top(st.PU1)
TOP_YC = st.beam_top(st.YC)
TOP_PF = st.beam_top(st.PF)
EDGE_H = 123
KN = lambda v: f"{v / 1000:.1f}".replace(".", ",")   # noqa: E731
F = dict(
    V_J=max(T["välipalkki"]["R_J"], T["harjapalkki"]["R_J"]),
    up_J=max(T["välipalkki"]["R_J_up"], T["harjapalkki"]["R_J_up"]),
    N_J=T["N_kannake"] * 1000,
    FvRd=T["K1_FvRd"], nb=T["K1_pultit"],
    N_pil=max(p["N"] for p in T["pilarit"].values()),
    up_pil=max(p["Nup_tot"] for p in T["pilarit"].values()),
    N_pil_reuna=max(p["N"] for n, p in T["pilarit"].items() if "reuna" in n),
    up_pil_reuna=max(p["Nup_tot"] for n, p in T["pilarit"].items() if "reuna" in n),
    up_vasa=T["F_vasa_ankkuri"],
    F_tanko=T["F_tanko"], F_side=T["F_side"], n_side=T["n_naula_side"],
    R_laatta=T["R_laatta"], H_J=T["H_J"] * 1000,
    up_cap=max(p["Nup"] for p in T["pilarit"].values()),
)
LII = T["liitokset"]                             # käyttöasteet statiikka.py:n kohdasta 8
PCT = lambda k: f"KA {LII[k] * 100:.0f} %"   # noqa: E731
# M12 8.8 kaksileikkeisenä ohuiden teräslevyjen välissä puussa (GL30c, kuorma syiden suuntaan), lyhytaik.
_d = 12
_fh = 0.082 * (1 - 0.01 * _d) * 390
_My = 0.3 * 800 * _d ** 2.6
FV_M12 = 2 * min(0.5 * _fh * 90 * _d, 1.15 * math.sqrt(2 * _My * _fh * _d)) * 0.9 / 1.3

LAYERS = {
    "K-EXIST": (8, None, 18), "K-LOG": (8, None, 25), "K-FRAME": (30, None, 35), "K-DECK": (3, None, 18),
    "K-POST": (4, None, 35), "K-BEAM": (5, None, 35), "K-RAFTER": (5, None, 25), "K-ROOF": (5, None, 18),
    "K-STEEL": (6, None, 35), "K-BOLT": (1, None, 25), "K-HIDDEN": (9, "HIDDEN", 18), "K-DIM": (2, None, 18),
    "K-TEXT": (7, None, 25), "K-LEVEL": (2, None, 18), "K-FRAME-SHEET": (7, None, 50), "K-GLASS": (140, None, 25),
    "K-CONC": (8, None, 35), "K-SOIL": (33, None, 13), "K-AXIS": (8, "DASHDOT", 13),
}
doc = msp = None


def start_sheet():
    global doc, msp
    doc = ezdxf.new("R2010", setup=True)
    doc.header["$INSUNITS"] = 4
    doc.header["$MEASUREMENT"] = 1
    doc.header["$LTSCALE"] = 2
    doc.header["$LWDISPLAY"] = 1
    msp = doc.modelspace()
    for name, (color, lt, lw) in LAYERS.items():
        lay = doc.layers.add(name, color=color)
        lay.dxf.lineweight = lw
        if lt:
            lay.dxf.linetype = lt


def text(s, x, y, h=TH, layer="K-TEXT", align=TA.BOTTOM_LEFT, rot=0):
    e = msp.add_text(s, height=h, rotation=rot, dxfattribs={"layer": layer, "style": "OpenSans"})
    e.set_placement((x, y), align=align)
    return e


TITLE_IDS = set()                                # otsikon osat: place() siirtää ne solun yläreunaan


def title(s, x, y, sub=None):
    ents = [text(s, x, y, TH_T)]
    ents.append(msp.add_line((x, y - 12), (x + len(s) * TH_T * 0.62, y - 12), dxfattribs={"layer": "K-TEXT"}))
    if sub:
        ents.append(text(sub, x, y - 52, TH * 0.9))
    TITLE_IDS.update(id(e) for e in ents)


def place(cell, fn, *args, center=True):
    """piirrä detalji ja siirrä se soluun (x0, y0, x1, y1): otsikko solun yläreunaan, kuva + viittaukset
    otsikon alle vaakasuunnassa keskitettynä; tarkistaa, että sisältö mahtuu soluun"""
    n0 = len(msp)
    TITLE_IDS.clear()
    fn(*args)
    ents = list(msp)[n0:]
    tit = [e for e in ents if id(e) in TITLE_IDS]
    body = [e for e in ents if id(e) not in TITLE_IDS]
    x0, y0, x1, y1 = cell
    top = y1 - (130 if tit else 0)
    bb = bbox.extents(body, fast=False)
    bw, bh = bb.size.x, bb.size.y
    assert bw <= x1 - x0 + 1 and bh <= top - y0 + 1, (f"{fn.__name__}: sisältö {bw:.0f} x {bh:.0f} ei mahdu soluun {x1 - x0} x {top - y0:.0f}")
    dx = x0 + ((x1 - x0 - bw) / 2 if center else 0) - bb.extmin.x
    dy = top - bb.extmax.y                                   # kuva heti otsikon alle
    for e in body:
        e.translate(dx, dy, 0)
    if tit:
        t0 = tit[0].dxf.insert
        tw = bbox.extents(tit, fast=False).size.x
        tx, ty = x0 + ((x1 - x0 - bw) / 2 if center else 0), y1 - TH_T
        tx = max(x0, min(tx, x1 - tw))                       # otsikko ei yli solun reunan
        for e in tit:
            e.translate(tx - t0.x, ty - t0.y, 0)


def finish_sheet(no, content):
    m = 75
    msp.add_lwpolyline([(m, m), (PAGE_W - m, m), (PAGE_W - m, PAGE_H - m), (m, PAGE_H - m)], close=True,
                       dxfattribs={"layer": "K-FRAME-SHEET"})
    tb = (PAGE_W - m - 1500, m, PAGE_W - m, m + 500)
    msp.add_lwpolyline([(tb[0], tb[1]), (tb[2], tb[1]), (tb[2], tb[3]), (tb[0], tb[3])], close=True,
                       dxfattribs={"layer": "K-FRAME-SHEET"})
    msp.add_line((tb[2] - 300, tb[1]), (tb[2] - 300, tb[1] + 200), dxfattribs={"layer": "K-FRAME-SHEET"})
    msp.add_line((tb[0], tb[1] + 200), (tb[2], tb[1] + 200), dxfattribs={"layer": "K-FRAME-SHEET"})
    for t_, x, y, h in (("KESÄKEITTIÖ VE2A - SAUNAN PÄÄTY", tb[0] + 40, tb[3] - 90, TH_SHEET * 0.8),
                        (content, tb[0] + 40, tb[3] - 180, TH_T),
                        ("VE2A: lasiseinä välipalkin linjassa, terassi katkaistu", tb[0] + 40, tb[1] + 120, TH),
                        (f"Luonnos {PVM}, 1:10 ja 1:5 (A3). Voimat: statiikkalaskelma.md",
                         tb[0] + 40, tb[1] + 40, TH * 0.85),
                        ("ARKKI", tb[2] - 270, tb[1] + 130, TH), (f"{no}/{N_SHEETS}", tb[2] - 270, tb[1] + 30,
                                                                  TH_SHEET)):
        text(t_, x, y, h)
    doc.header["$PLIMMIN"] = (0, 0)
    doc.header["$PLIMMAX"] = (420, 297)
    doc.header["$PSVPSCALE"] = 1 / SCALE
    lay = doc.layouts.new("A3 1-10")
    lay.page_setup(size=(420, 297), margins=(0, 0, 0, 0), units="mm")
    lay.add_viewport(center=(210, 148.5), size=(420, 297), view_center_point=(PAGE_W / 2, PAGE_H / 2),
                     view_height=297 * SCALE)
    doc.set_modelspace_vport(height=PAGE_H * 1.05, center=(PAGE_W / 2, PAGE_H / 2))
    doc.audit()
    path = OUT.format(no, SHEET_NAMES[no])
    doc.saveas(path)
    print("saved", path)


class V:
    """paikallinen näkymä: (u, v) mm -> arkki; k = 1 (1:10) tai 2 (1:5)"""

    def __init__(self, ox, oy, k=1.0):
        self.ox, self.oy, self.k = ox, oy, k

    def M(self, u, v):
        return (self.ox + u * self.k, self.oy + v * self.k)

    def line(self, a, b, layer):
        msp.add_line(self.M(*a), self.M(*b), dxfattribs={"layer": layer})

    def pl(self, pts, layer, closed=False):
        msp.add_lwpolyline([self.M(*p) for p in pts], close=closed, dxfattribs={"layer": layer})

    def rect(self, u0, v0, u1, v1, layer):
        self.pl([(u0, v0), (u1, v0), (u1, v1), (u0, v1)], layer, True)

    def circle(self, u, v, r, layer):
        msp.add_circle(self.M(u, v), r * self.k, dxfattribs={"layer": layer})

    def hatch(self, pts, layer, pattern="ANSI31", scale=1.0):
        h = msp.add_hatch(color=256, dxfattribs={"layer": layer})
        if pattern == "SOLID":
            h.set_solid_fill(color=256)
        else:
            h.set_pattern_fill(pattern, scale=scale)
        h.paths.add_polyline_path([self.M(*p) for p in pts], is_closed=True)

    def wood(self, u0, v0, u1, v1, layer="K-FRAME", cross=True):
        """puu poikkileikkauksessa: suorakaide + ristiviivat"""
        self.rect(u0, v0, u1, v1, layer)
        if cross:
            self.line((u0, v0), (u1, v1), layer)
            self.line((u0, v1), (u1, v0), layer)

    def steel(self, u0, v0, u1, v1):
        self.rect(u0, v0, u1, v1, "K-STEEL")
        self.hatch([(u0, v0), (u1, v0), (u1, v1), (u0, v1)], "K-STEEL", "SOLID")

    def bolt_h(self, u0, u1, v, d=12):
        """pultti kuvan tasossa vaakasuunnassa (u0..u1), mutteri ja aluslevy päissä"""
        self.line((u0, v), (u1, v), "K-BOLT")
        self.line((u0, v - d / 2), (u1, v - d / 2), "K-BOLT")
        self.line((u0, v + d / 2), (u1, v + d / 2), "K-BOLT")
        for u, s in ((u0, -1), (u1, 1)):
            self.rect(u + s * 0, v - d, u + s * d * 0.8, v + d, "K-BOLT")

    def bolt_end(self, u, v, d=12):
        """pultti kohtisuoraan kuvan tasoa vastaan: kuusiokanta + reikä"""
        r = d * 0.9
        pts = [(u + r * math.cos(math.radians(30 + 60 * i)), v + r * math.sin(math.radians(30 + 60 * i)))
               for i in range(6)]
        self.pl(pts, "K-BOLT", True)
        self.circle(u, v, d / 2, "K-BOLT")

    def dim_h(self, u0, u1, v, off, label=None):
        (x0, y0), (x1, _) = self.M(u0, v), self.M(u1, v)
        yb = y0 + off
        s = 1 if off > 0 else -1
        for x in (x0, x1):
            msp.add_line((x, y0 + s * 8), (x, yb + s * 8), dxfattribs={"layer": "K-DIM"})
            msp.add_line((x - 8, yb - 8), (x + 8, yb + 8), dxfattribs={"layer": "K-DIM"})
        msp.add_line((min(x0, x1) - 10, yb), (max(x0, x1) + 10, yb), dxfattribs={"layer": "K-DIM"})
        text(label or f"{round(abs(u1 - u0))}", (x0 + x1) / 2, yb + 6, TH * 0.8, "K-DIM", TA.BOTTOM_CENTER)

    def dim_v(self, v0, v1, u, off, label=None):
        (x0, y0), (_, y1) = self.M(u, v0), self.M(u, v1)
        xb = x0 + off
        s = 1 if off > 0 else -1
        for y in (y0, y1):
            msp.add_line((x0 + s * 8, y), (xb + s * 8, y), dxfattribs={"layer": "K-DIM"})
            msp.add_line((xb - 8, y - 8), (xb + 8, y + 8), dxfattribs={"layer": "K-DIM"})
        msp.add_line((xb, min(y0, y1) - 10), (xb, max(y0, y1) + 10), dxfattribs={"layer": "K-DIM"})
        text(label or f"{round(abs(v1 - v0))}", xb - 6, (y0 + y1) / 2, TH * 0.8, "K-DIM", TA.BOTTOM_CENTER, 90)

    def lead(self, u, v, dx, dy, s, layer="K-TEXT"):
        """viittausteksti: viiva kohteesta (u, v) arkin siirtymään (dx, dy), teksti viivan päähän"""
        x0, y0 = self.M(u, v)
        x1, y1 = x0 + dx, y0 + dy
        sgn = 1 if dx >= 0 else -1
        msp.add_line((x0, y0), (x1, y1), dxfattribs={"layer": "K-TEXT"})
        msp.add_line((x1, y1), (x1 + sgn * 30, y1), dxfattribs={"layer": "K-TEXT"})
        msp.add_circle((x0, y0), 4, dxfattribs={"layer": "K-TEXT"})
        lines = s.split("\n")
        for i, ln in enumerate(lines):
            text(ln, x1 + sgn * 36, y1 - 8 - i * TH * 1.15, TH * 0.8, layer,
                 TA.MIDDLE_LEFT if sgn > 0 else TA.MIDDLE_RIGHT)

    def level(self, u, v, label, length=120):
        x, y = self.M(u, v)
        msp.add_line((x, y), (x + length, y), dxfattribs={"layer": "K-LEVEL"})
        msp.add_lwpolyline([(x + 25, y), (x + 15, y + 18), (x + 35, y + 18)], close=True,
                           dxfattribs={"layer": "K-LEVEL"})
        text(label, x, y + 24, TH * 0.75, "K-LEVEL")

    def brk_v(self, u, v0, v1, layer):
        """katkoviiva pystysuuntaan"""
        vm = (v0 + v1) / 2
        self.pl([(u, v0), (u, vm - 12), (u + 8, vm - 4), (u - 8, vm + 4), (u, vm + 12), (u, v1)], layer)

    def brk_h(self, u0, u1, v, layer):
        um = (u0 + u1) / 2
        self.pl([(u0, v), (um - 12, v), (um - 4, v + 8), (um + 4, v - 8), (um + 12, v), (u1, v)], layer)


def lv(z):
    return f"{z / 1000:+.3f}".replace(".", ",")


def notes(x, y, rows, w=1400, h=TH * 0.85):
    for s_ in rows:
        if s_.startswith("#"):
            y -= h * 1.9
            text(s_[1:], x, y, TH)
            msp.add_line((x, y - 8), (x + w, y - 8), dxfattribs={"layer": "K-TEXT"})
            y -= 12
        else:
            y -= h * 1.45
            text(s_, x, y, h)
    return y


# ================================================================ apufunktiot detaljeille
def callouts(v, items, x_col, y_top, gap=14):
    """viittaustekstit palstaan: items = [(u, v, teksti, taso)], järjestetään kiinnityspisteen korkeuden mukaan
    ylhäältä alas, jotta viivat eivät risteä; teksti vasemmalle tasattuna x_col:iin"""
    pts = sorted(items, key=lambda it: -v.M(it[0], it[1])[1])
    y = y_top
    for u, vv, s, lay in pts:
        lines = s.split("\n")
        x0, y0 = v.M(u, vv)
        yt = y - TH * 0.4
        msp.add_line((x0, y0), (x_col - 40, yt), dxfattribs={"layer": "K-TEXT"})
        msp.add_line((x_col - 40, yt), (x_col - 8, yt), dxfattribs={"layer": "K-TEXT"})
        msp.add_circle((x0, y0), 4, dxfattribs={"layer": "K-TEXT"})
        for i, ln in enumerate(lines):
            text(ln, x_col, y - TH * 0.8 - i * TH * 1.1, TH * 0.8, lay)
        y -= len(lines) * TH * 1.1 + gap + TH * 0.3


def logs_side(v, u0, u1, z0, z1, zref):
    """hirsiseinä leikattuna (hirret kohtisuoraan kuvan tasoa vastaan); v = z - zref"""
    k0 = math.floor((z0 + zref) / LOG_H)
    while k0 * LOG_H - zref < z1:
        a, b = max(k0 * LOG_H - zref, z0), min((k0 + 1) * LOG_H - zref, z1)
        v.rect(u0, a, u1, b, "K-LOG")
        if b - a > LOG_H * 0.6:
            v.line((u0 + 15, a + 15), (u1 - 15, b - 15), "K-LOG")
            v.line((u0 + 15, b - 15), (u1 - 15, a + 15), "K-LOG")
        k0 += 1


def conc(v, pts, sc=0.8):
    v.pl(pts, "K-CONC", True)
    h = msp.add_hatch(color=256, dxfattribs={"layer": "K-CONC"})
    h.set_pattern_fill("AR-CONC", scale=sc)
    h.paths.add_polyline_path([v.M(*p) for p in pts], is_closed=True)


# ================================================================ ARKKI 5: K1 JA K3
def det_K1_side(ox, oy, colx):
    zb = TOP_PU1 - PH
    v = V(ox, oy, 2)                                    # 1:5, u = x - WALL_J, v = z - palkin alapinta
    logs_side(v, -LOG_T, 0, -200, 380, zb)
    v.rect(10, 0, 400, PH, "K-BEAM")
    v.brk_v(400, 0, PH, "K-BEAM")
    for i in range(1, 6):
        v.line((10, PH * i / 6), (385, PH * i / 6), "K-BEAM")
    v.steel(0, -130, 10, 180)                           # taustalevy
    v.steel(10, -8, 120, 0)                             # hylly
    v.rect(10, 0, 140, 150, "K-STEEL")                  # sivulevy
    for zz in (-70, 120):
        v.bolt_h(-LOG_T - 12, 22, zz, 16)
        v.steel(-LOG_T - 6, zz - 30, -LOG_T, zz + 30)
    for zz in (50, 115):
        v.bolt_end(100, zz, 12)
    v.dim_h(-LOG_T, 0, -200, -60)
    v.dim_h(10, 120, -8, -170, "110")
    v.dim_v(0, PH, 400, 70)
    v.dim_v(-130, 180, 0, -330)
    v.level(180, PH, lv(TOP_PU1), 180)
    callouts(v, [(-LOG_T / 2, 340, f"hirsipääty J (olemassa), t = {LOG_T} (mitattu)", "K-LOG"),
                 (5, 170, "taustalevy 200x310x10", "K-STEEL"),
                 (135, 150, "sivulevyt 2 kpl 130x150x6", "K-STEEL"),
                 (100, 115, "2 x M12 8.8 palkin ja sivulevyjen läpi, 90 palkin\npäästä, 50 ja 115 alapinnasta (nosto, aksiaalivoima)", "K-BOLT"),
                 (300, PH - 20, f"väli-/harjapalkki {PAL.nimi}", "K-BEAM"),
                 (60, -4, "hylly 110x110x8, tukipinta 100", "K-STEEL"),
                 (-LOG_T - 3, 120, "aluslevyt 60x60x6 hirren sisäpinnassa", "K-BOLT"),
                 (-60, -70, "4 x M16 8.8 läpipultti hirren läpi,\nkahteen hirsikerrokseen, reuna hirren\n"
                  "yläpinnasta ≥ 64, väli ≥ 64", "K-BOLT")], colx, oy + 380 * 2 + 20)
    title("5.1  K1 PALKIN KANNAKE HIRSIPÄÄTYYN 1:5", 150, 2860, "sivuleikkaus välipalkin keskilinjasta")


def det_K1_front(ox, oy, colx):
    zb = TOP_PU1 - PH
    w = V(ox, oy, 2)                                    # u = y - PU1, v = z - palkin alapinta
    for k_ in range(-4, 6):
        a, b = k_ * LOG_H - (zb % LOG_H), (k_ + 1) * LOG_H - (zb % LOG_H)
        if b > -200 and a < 380:
            w.rect(-220, max(a, -200), 220, min(b, 380), "K-LOG")
    w.rect(-100, -130, 100, 180, "K-STEEL")
    w.wood(-PB / 2, 0, PB / 2, PH, "K-BEAM")
    w.brk_h(-PB / 2 - 10, PB / 2 + 10, PH, "K-BEAM")
    w.steel(-PB / 2 - 6, 0, -PB / 2, 150)
    w.steel(PB / 2, 0, PB / 2 + 6, 150)
    w.steel(-PB / 2 - 6, -8, PB / 2 + 6, 0)
    for yy in (-55, 55):
        w.bolt_end(yy, -70, 16)
    for yy in (-73, 73):
        w.bolt_end(yy, 120, 16)
    for zz in (50, 115):
        w.bolt_h(-PB / 2 - 20, PB / 2 + 20, zz, 12)
    w.dim_h(-100, 100, -130, -110)
    w.dim_h(-55, 55, -70, -170)
    w.dim_h(-73, 73, 120, 290 + 0)
    w.dim_v(-70, 120, -100, -60)
    callouts(w, [(-220, 340, "hirsikerrokset (olemassa)", "K-LOG"),
                 (73, 120, "M16 ylempi pari palkin sivuilla", "K-BOLT"),
                 (PB / 2 + 6, 140, "sivulevyt 6 mm", "K-STEEL"),
                 (PB / 2 + 20, 45, "2 x M12 8.8 palkin läpi", "K-BOLT"),
                 (90, -100, "taustalevy 200x310x10, hitsattu\nhylly ja sivulevyt", "K-STEEL"),
                 (55, -70, "M16 alempi pari", "K-BOLT")], colx, oy + 380 * 2 + 20)
    title("5.2  K1 NÄKYMÄ KEITTIÖSTÄ 1:5", ox - 520, 2860, "harjapalkin kannake samanlainen")


def det_K3(ox, oy, colx):
    zt = TOP_PU1 - PH
    v = V(ox, oy, 1)                                    # 1:10, u = y - PU1, v = z - pilarin yläpää
    v.wood(-P / 2, -380, P / 2, 0, "K-POST", cross=False)
    v.brk_h(-P / 2 - 20, P / 2 + 20, -380, "K-POST")
    v.wood(-PB / 2, 0, PB / 2, PH, "K-BEAM")
    v.steel(-P / 2 - 6, -8, P / 2 + 6, 0)
    v.steel(-PB / 2 - 6, 0, -PB / 2, 140)
    v.steel(PB / 2, 0, PB / 2 + 6, 140)
    v.steel(-P / 2 - 6, -200, -P / 2, -8)
    v.steel(P / 2, -200, P / 2 + 6, -8)
    for zz in (50, 105):
        v.bolt_h(-PB / 2 - 22, PB / 2 + 22, zz, 12)
    for zz in (-90, -160):
        v.bolt_h(-P / 2 - 22, P / 2 + 22, zz, 12)
    v.dim_h(-P / 2, P / 2, -380, -50)
    v.dim_v(0, PH, -PB / 2 - 6, -60)
    v.level(P / 2 + 60, PH, lv(TOP_PU1), 120)
    callouts(v, [(PB / 2 + 6, 120, "pilarihattu hitsattu: pohjalevy 130x130x8,\nsivulevyt 6 mm", "K-STEEL"),
                 (PB / 2 + 22, 50, "2 x M12 8.8 palkin läpi", "K-BOLT"),
                 (P / 2 + 22, -160, "2 x M12 8.8 pilarin läpi,\n≥ 90 pilarin yläpäästä, väli 70", "K-BOLT"),
                 (0, -300, "pilari GL30c 115x115", "K-POST"),
                 (0, PH - 40, f"välipalkki {PAL.nimi}, jatkuu yli\n(uloke päätyräystääseen {st.RX1 - 48 - st.X_OUT:.0f})", "K-BEAM")],
             colx, oy + PH + 40)
    title("5.3  K3 VÄLI-/HARJAPALKKI PÄÄTYPILARIN PÄÄLLÄ 1:10", 150, 1420, "näkymä päädystä; sivusta pultit "
          "porrastettu ±30")


def sheet5():
    start_sheet()
    place((110, 1440, 2050, 2870), det_K1_side, 560, 1990, 1460)
    place((2150, 1440, 4090, 2870), det_K1_front, 2700, 1990, 3260)
    place((110, 110, 2050, 1380), det_K3, 450, 860, 800)
    place((2200, 640, 4090, 1380), notes, 2150, 1430, ["#K1 mitoitusvoimat (kannake hirsipäätyyn)",
                       f"pystykuorma V_Ed = {KN(F['V_J'])} kN (välipalkki), nosto {KN(F['up_J'])} kN",
                       f"aksiaalivoima N_Ed = ±{KN(F['N_J'])} kN (tuuli päätyyn)",
                       f"M16 hirteen F_v,Rd = {KN(F['FvRd'])} kN/pultti; 4 pulttia, leikkaus + veto "
                       f"(epäkeskisyys) {PCT('K1')}",
                       "Edellyttää hirttä kannakkeen kohdalla (ei kevyttä päätykolmiota)",
                       "- tarkistetaan avaamalla; hylly tasataan kiilalevyin",
                       "#K3 mitoitusvoimat (pilarihattu)",
                       f"puristus N_Ed = {KN(F['N_pil'])} kN (välipalkin pilari)",
                       f"nosto N_Ed = {KN(F['up_cap'])} kN (katto; vetotangot vain alapäähän)",
                       f"tukipaine, pultit ja reunapalkin M10 {PCT('K3')}",
                       "puristus pohjalevyn kautta pilarin päähän",
                       "#Yleistä",
                       "Teräsosat S355 kuumasinkitty, pultit 8.8 HDG aluslevyin.",
                       "Valmistajan tuotteita voi käyttää, kun kapasiteetti ≥ mitoitusvoima.",
                       "Luonnos - rakennesuunnittelija tarkistaa."], 1850, center=False)
    finish_sheet(5, "Liitosdetaljit: palkkien kannake ja pilarihattu")


# ================================================================ ARKKI 6: VASAT, REUNAPALKKI, PILARIKENKÄ
def det_edge(ox, oy, colx):
    zt = TOP_PF - EDGE_H
    v = V(ox, oy, 1)                                    # 1:10, u = y - PF, v = z - pilarin yläpää
    v.wood(-P / 2, -330, P / 2, 0, "K-POST", cross=False)
    v.brk_h(-P / 2 - 20, P / 2 + 20, -330, "K-POST")
    v.wood(-24, 0, 24, EDGE_H, "K-BEAM")
    v.steel(-P / 2 - 6, -8, P / 2 + 6, 0)
    v.steel(-30, 0, -24, 100)
    v.steel(24, 0, 30, 100)
    v.steel(-P / 2 - 6, -170, -P / 2, -8)
    v.steel(P / 2, -170, P / 2 + 6, -8)
    v.bolt_h(-50, 50, 50, 10)
    for zz in (-90, -150):
        v.bolt_h(-P / 2 - 22, P / 2 + 22, zz, 12)
    top = lambda u: st.ktop(st.PF + u) - 50 - zt                # noqa: E731
    bot = lambda u: top(u) - 98 / COS                            # noqa: E731
    u0, u1 = -592, 800
    v.pl([(u0, top(u0)), (u1, top(u1))], "K-RAFTER")
    v.pl([(u0, bot(u0)), (-24, bot(-24)), (-24, EDGE_H), (24, EDGE_H), (24, bot(24)), (u1, bot(u1))], "K-RAFTER")
    v.line((u0, top(u0)), (u0, bot(u0)), "K-RAFTER")
    v.brk_v(u1, bot(u1), top(u1), "K-RAFTER")
    for uu in range(u0 + 40, u1, 300):
        a = top(uu)
        v.rect(uu - 25, a, uu + 25, a + 25, "K-ROOF")
    v.pl([(u0, top(u0) + 25), (u1, top(u1) + 25)], "K-ROOF")
    v.pl([(u0, top(u0) + 50), (u1, top(u1) + 50)], "K-ROOF")
    v.rect(u0 - 22, bot(u0) - 20, u0, top(u0) + 10, "K-FRAME")
    v.steel(24, EDGE_H, 27, EDGE_H + 70)
    v.dim_v(0, EDGE_H, -P / 2, -150)
    v.level(P / 2 + 40, 0, lv(zt) + " pilarin yläpää", 140)
    callouts(v, [(300, top(300) + 50, "valokate, ruoteet 25x50 (jako katteen mukaan)", "K-ROOF"),
                 (500, top(500) - 20, "vasa 48x98 C24 k900, lintulovi 30\nreunapalkin kohdalla", "K-RAFTER"),
                 (26, EDGE_H + 60, f"kattotuoliankkuri jokaiseen vasaan, nosto\n"
                  f"{KN(F['up_vasa']['reunapalkki'] * 1000)} kN: ≥ 2 x 4 ankkurinaulaa 4,0x40", "K-STEEL"),
                 (0, EDGE_H / 2, "reunapalkki 48x123 C24", "K-BEAM"),
                 (P / 2 + 6, -40, "pilarihattu 48:lle palkille: sivulevyt 6,\n1 x M10 palkin, 2 x M12 pilarin läpi (≥ 90 päästä)",
                  "K-STEEL"),
                 (u0 - 11, bot(u0), "räystäslauta / otsalauta", "K-FRAME"),
                 (0, -280, "pilari GL30c 115x115", "K-POST")], colx, oy + 620)
    title("6.1  REUNAPALKKI PILARIN PÄÄLLÄ JA VASAN LIITOS 1:10", 150, 2860,
          "leikkaus etureunan pilarin kohdalta (y −8), takareuna samoin")


def det_ridge(ox, oy, colx):
    zt = TOP_YC - PH
    v = V(ox, oy, 1)                                    # 1:10, u = y - YC, v = z - palkin alapinta
    v.wood(-PB / 2, 0, PB / 2, PH, "K-BEAM")
    v.brk_h(-PB / 2 - 20, PB / 2 + 20, 0, "K-BEAM")
    top = lambda u: st.ktop(st.YC + u) - 50 - zt                # noqa: E731
    bot = lambda u: top(u) - 98 / COS                            # noqa: E731
    for s_ in (-1, 1):
        ue = s_ * 450
        v.pl([(ue, top(ue)), (s_ * 3, top(s_ * 3))], "K-RAFTER")
        v.pl([(ue, bot(ue)), (s_ * PB / 2, bot(s_ * PB / 2)), (s_ * PB / 2, PH), (s_ * 3, PH), (s_ * 3, top(s_ * 3))],
             "K-RAFTER")
        v.brk_v(ue, bot(ue), top(ue), "K-RAFTER")
        v.steel(s_ * PB / 2, PH - 2, s_ * (PB / 2 + 3), PH + 60)
    v.rect(-150, top(150) - 40, 150, top(0) - 15, "K-STEEL")
    v.pl([(-450, top(-450) + 50), (0, top(0) + 50), (450, top(450) + 50)], "K-ROOF")
    v.rect(-60, top(0) + 50, 60, top(0) + 75, "K-ROOF")
    v.level(-PB / 2 - 380, PH, lv(TOP_YC), 140)
    callouts(v, [(0, top(0) + 75, "harjalista / valokatteen harjaprofiili", "K-ROOF"),
                 (120, top(120) - 30, "naulalevy 2 kpl (vasaparin molemmin puolin),\nankkurinaulat 4,0x40", "K-STEEL"),
                 (PB / 2 + 2, PH + 40, f"kattotuoliankkuri molemmin puolin, nosto "
                  f"{KN(F['up_vasa']['harjapalkki'] * 1000)} kN\n(välipalkilla {KN(F['up_vasa']['välipalkki'] * 1000)} kN, "
                  "sama ratkaisu)", "K-STEEL"),
                 (0, PH / 2, f"harjapalkki {PAL.nimi}", "K-BEAM")], colx, oy + 440)
    title("6.2  VASAT HARJAPALKIN PÄÄLLÄ 1:10", 2130, 2860, "välipalkilla vasa jatkuu, lintulovi ja ankkuri samoin")


def det_K4_plan(ox_p, oy_p, colx_p):
    av = T["anturapalkki"]["bv"]
    v = V(ox_p, oy_p, 2)                                # pohja 1:5: u = x - pilari, v = y - PR (ulos +)
    conc(v, [(-260, P / 2 - av), (260, P / 2 - av), (260, P / 2), (-260, P / 2)])
    v.brk_v(-260, P / 2 - av, P / 2, "K-CONC")
    v.brk_v(260, P / 2 - av, P / 2, "K-CONC")
    v.rect(-80, -50, 80, 50, "K-STEEL")
    v.rect(-P / 2, -P / 2, P / 2, P / 2, "K-HIDDEN")
    for uu in (-55, 55):
        v.circle(uu, 0, 7, "K-BOLT")
        v.circle(uu, 0, 12, "K-BOLT")
    v.dim_h(-80, 80, -50, -50)
    v.dim_h(-55, 55, 0, -220)
    v.dim_v(0, P / 2, 80, 40, "57")
    v.dim_v(P / 2 - av, P / 2, 260, 75)
    callouts(v, [(-200, P / 2, "varren ulkopinta = takaseinän ulkopinta", "K-CONC"),
                 (55, 0, "2 x M12 kemiallinen ankkuri palkin suuntaisesti,\nh_ef ≥ 110, reunaetäisyys 57", "K-BOLT"),
                 (-P / 2, -P / 2, "pilari 115x115 (katkoviiva)", "K-HIDDEN"),
                 (70, -50, "pohjalevy 160x100x10", "K-STEEL")], colx_p, oy_p + 160)
    title("6.3  K4 PILARIKENKÄ ANTURAPALKKIIN, POHJA 1:5", 150, 1640, "takalinja; etu- ja päätylinjalla varren keskellä")


def det_K4_sec(ox_s, oy_s, colx_s):
    av = T["anturapalkki"]["bv"]
    w = V(ox_s, oy_s, 2)                                # leikkaus 1:5: u = y - PR, v = z + 130
    conc(w, [(P / 2 - av, -160), (P / 2, -160), (P / 2, 0), (P / 2 - av, 0)])
    w.brk_h(P / 2 - av, P / 2, -160, "K-CONC")
    w.steel(-50, 0, 50, 10)
    w.steel(-10, 10, 10, 30)
    w.steel(-P / 2, 30, P / 2, 36)
    w.steel(-4, 36, 4, 230)
    w.rect(-P / 2, 36, P / 2, 260, "K-POST")
    w.brk_h(-P / 2 - 10, P / 2 + 10, 260, "K-POST")
    for zz in (125, 195):
        w.bolt_h(-P / 2 - 14, P / 2 + 14, zz, 12)
    w.line((0, -110), (0, 15), "K-BOLT")
    w.dim_v(0, 30, -P / 2, -50, "30")
    w.dim_h(P / 2 - av, P / 2, -160, -50)
    callouts(w, [(P / 2, 220, "pilari GL30c 115x115, keskiuraan levy 8 mm", "K-POST"),
                 (P / 2 + 14, 195, "2 x M12 8.8, ≥ 90 pilarin alapäästä, väli 70", "K-BOLT"),
                 (10, 20, "säädettävä pilarikenkä, rako puuhun ≥ 20,\nnostokestävä", "K-STEEL"),
                 (0, -60, "ankkuri M12, h_ef ≥ 110", "K-BOLT"),
                 (P / 2 - 40, -140, f"anturapalkin varsi {av:.0f}, yläpinta −0,130", "K-CONC")], colx_s, oy_s + 520)
    title("6.4  K4 LEIKKAUS 1:5", ox_s - 300, 1640)


def sheet6():
    start_sheet()
    place((110, 1700, 2300, 2870), det_edge, 760, 2050, 1700)
    place((2400, 2100, 4090, 2870), det_ridge, 2780, 2200, 3280)
    place((110, 700, 2300, 1620), det_K4_plan, 650, 1200, 1300)
    place((2400, 640, 4090, 2020), det_K4_sec, 2650, 1020, 2950)
    place((110, 110, 2300, 620), notes, 150, 720, ["#Mitoitusvoimat",
                     f"reunapilari: puristus {KN(F['N_pil_reuna'])} kN, nosto {KN(F['up_pil_reuna'])} kN "
                     "(kulma, sis. vetotangot)",
                     f"pilarikenkä K4: puristus {KN(F['N_pil'])} kN, nosto {KN(F['up_pil'])} kN, vaakavoima ≤ 2 kN",
                     f"ankkurit (EN 1992-4 yksinkertaistettu, τ_Rk oletus) {PCT('K4')};",
                     f"kattotuoliankkuri {PCT('K2')}; tarkistetaan tuotteen arvoilla",
                     "vaihtoehto valuun asennettavat kierretangot M12 + hakaset"], 2150, center=False)
    finish_sheet(6, "Liitosdetaljit: vasat, reunapalkki, pilarikenkä")


# ================================================================ ARKKI 7: LATTIA, JÄYKISTYS, LASITUKSET
def det_K5(ox, oy, colx):
    v = V(ox, oy, 1)                                    # 1:10, u = x - laatan pääty, v = z
    conc(v, [(-300, -250), (0, -250), (0, 0), (-300, 0)])
    v.brk_v(-300, -250, 0, "K-CONC")
    v.rect(10, -123, 300, 0, "K-FRAME")
    v.brk_v(300, -123, 0, "K-FRAME")
    v.rect(-300, 0, 300, 28, "K-DECK")
    v.steel(0, -123, 8, -10)
    v.steel(8, -123, 100, -115)
    for zz in (-90, -40):
        v.bolt_h(-70, 8, zz, 10)
    for uu in (35, 75):
        v.line((uu, -115), (uu, -60), "K-BOLT")
    v.level(-290, 28, "+0,028", 100)
    callouts(v, [(150, 14, "kansilauta 28x120", "K-DECK"),
                 (250, -60, "pituuspalkki 2x48x123 kyll., rako 10", "K-FRAME"),
                 (4, -60, f"kulmateräs L100x100x8, pituus 120,\n2 x betoniruuvi ø10 (h_ef ≥ 60),\n"
                  f"4 x ruuvi 6x60 palkkiin; R_Ed = {KN(F['R_laatta'])} kN", "K-STEEL"),
                 (-150, -150, "laatan reuna (olemassa),\nkunto tarkistetaan", "K-CONC")], colx, oy + 120)
    title("7.1  K5 PITUUSPALKKI LAATAN REUNAAN 1:10", 150, 2860, "terassilaatan pääty / seinälinja J")


def det_rod(ox, oy, colx):
    v = V(ox, oy, 2)                                    # 1:5, näkymä pilarin sisäpintaan
    v.rect(-P / 2, -150, P / 2, 250, "K-POST")
    v.brk_h(-P / 2 - 10, P / 2 + 10, -150, "K-POST")
    v.brk_h(-P / 2 - 10, P / 2 + 10, 250, "K-POST")
    v.steel(-40, -60, 40, 100)
    for zz in (-30, 70):
        v.bolt_end(0, zz, 12)
    v.steel(40, 10, 70, 30)
    v.circle(60, 20, 7, "K-BOLT")
    ang = math.radians(62)
    x2, z2 = 60 + 230 * math.cos(ang), 20 + 230 * math.sin(ang)
    v.line((60, 20), (x2, z2), "K-BOLT")
    v.line((64, 18), (x2 + 4, z2 - 2), "K-BOLT")
    callouts(v, [(x2 - 20, z2 - 40, f"vetotanko M12 (4.6), haarukkapää,\nkiristin keskellä; F_Ed = {KN(F['F_tanko'])} kN",
                  "K-BOLT"),
                 (40, 80, "levy 80x160x8 + korvake, 2 x M12 8.8 läpipultti\npilarin läpi (alapäässä alempi ≥ 90 pilarin päästä)", "K-STEEL"),
                 (-P / 2, -100, "päätypilari 115x115", "K-POST")], colx, oy + 520)
    title("7.2  VETOTANGON PÄÄ 1:5", ox - 250, 2860, "pilarin sisäpinta; ylä- ja alapää samoin")


def det_glasswall(ox, oy, colx):
    v = V(ox, oy, 2)                                    # 1:5, u = y - PU1, v = z - välipalkin alapinta
    v.wood(-PB / 2, 0, PB / 2, 140, "K-BEAM", cross=False)
    v.brk_h(-PB / 2 - 10, PB / 2 + 10, 140, "K-BEAM")
    v.steel(-PB / 2, -6, PB / 2, 0)
    v.steel(-PB / 2, -60, -PB / 2 + 5, -6)
    v.steel(PB / 2 - 5, -60, PB / 2, -6)
    v.rect(-45, -260, 45, -21, "K-GLASS")
    v.brk_h(-55, 55, -260, "K-GLASS")
    v.rect(-PB / 2 + 5, -21, PB / 2 - 5, -6, "K-HIDDEN")
    for zz in (-200, -120):
        v.line((-50, zz), (50, zz), "K-HIDDEN")
    v.dim_v(-21, -6, PB / 2, 50, "15")
    callouts(v, [(0, 100, f"välipalkki {PAL.nimi}", "K-BEAM"),
                 (PB / 2, -40, "U-profiili 100x60x5, ruuvit palkkiin k300;\nkarmi liukuu, ei pystysuuntaista kiinnitystä",
                  "K-STEEL"),
                 (0, -13, "liikevara ≥ 15 (palkin taipuma ≈ 10),\nelastinen tiiviste", "K-HIDDEN"),
                 (45, -160, "karmitolppa GL30c 90x90", "K-GLASS")], colx, oy + 330)
    title("7.3  LASISEINÄN YLÄLIITOS VÄLIPALKKIIN 1:5", ox - 250, 2860, "y 1046; liukuoven yläkisko samaan liikevaraan")


def det_gable_door(ox, oy, colx):
    gi = st.GABLE_IN
    zh = TOP_PF - EDGE_H
    v = V(ox, oy, 1)                                    # 1:10, u = x - pilarin ulkopinta, v = z katkaistuna

    def zc(z):
        return z if z <= 300 else z - 1450
    v.rect(-P, -123, gi, 0, "K-HIDDEN")
    v.rect(-P - 150, 0, gi, 28, "K-DECK")
    v.rect(-P, 28, 0, 300, "K-POST")
    v.rect(-P, zc(1750), 0, zc(zh + 300), "K-POST")
    v.brk_h(-P - 10, gi + 10, 300, "K-POST")
    v.brk_h(-P - 10, gi + 10, zc(1750), "K-POST")
    v.wood(0, zc(zh), 48, zc(zh + 98), "K-BEAM")
    for xk in (35, 70, 105):
        v.steel(xk - 12, 28, xk + 12, 40)
        v.rect(xk - 6, 40, xk + 6, 300, "K-GLASS")
        v.rect(xk - 6, zc(1750), xk + 6, zc(zh - 60), "K-GLASS")
    v.steel(5, zc(zh - 60), 125, zc(zh))
    # päätykolmio (11.12.): runko lappeellaan ylätuen päällä, naulausrimat (alin ylätuen kyljessä), peiterimalauta
    v.wood(0, zc(zh + 98), 48, zc(zh + 300), "K-FRAME", cross=False)
    v.wood(48, zc(zh), 70, zc(zh + 98), "K-FRAME")
    v.wood(48, zc(zh + 200), 70, zc(zh + 300), "K-FRAME")
    v.rect(70, zc(zh + 8), 92, zc(zh + 300), "K-FRAME")
    v.pl([(92, zc(zh + 45)), (96, zc(zh + 45)), (96, zc(zh + 3)), (135, zc(zh + 3)), (135, zc(zh - 12))], "K-STEEL")
    v.dim_h(0, gi, 0, -170, f"{gi}")
    v.level(gi + 40, 28, "+0,028", 100)
    v.level(gi + 40, zc(zh), lv(zh), 100)
    callouts(v, [(24, zc(zh + 260), "päätykolmio: runko 48x98 k600 lappeellaan, yläjuoksu\n48x98 lappeen suuntaan palkkien väliin (kulmaraudat),\nnaulausrimat 22x100 k600 (alin ylätukeen),\n"
                  "peiterimalaudoitus, ei vaneria", "K-FRAME"),
                 (120, zc(zh + 3), "vesipelti yläkiskon päälle", "K-STEEL"),
                 (24, zc(zh + 70), "ylätuki 48x98 C24 pilarien ulkopinnassa,\n2 x ruuvi 8x160 / pilari", "K-BEAM"),
                 (65, zc(zh - 30), "yläkisko, 3 rataa", "K-STEEL"),
                 (-P / 2, zc(1850), "päätypilari", "K-POST"),
                 (70, 200, "liukuovet 4 lehteä", "K-GLASS"),
                 (70, 34, f"alakisko 3 rataa lattialla, {gi} pilarin\nulkopinnasta lattian reunaan", "K-STEEL")],
             colx, 1540)
    title("7.4  PÄÄDYN YLÄTUKI, PÄÄTYKOLMIO JA LIUKUOVIKISKOT 1:10", 150, 1640, "leikkaus x-z, korkeus katkaistu")


def det_strap(ox, oy, colx):
    v = V(ox, oy, 1)                                    # 1:10 pohja, u = x - 5674, v = y - 1350
    v.rect(-150, -420, -44, 420, "K-LOG")
    v.wood(-24, -420, 24, 420, "K-RAFTER", cross=False)
    v.wood(-44, -50, -24, 50, "K-FRAME", cross=False)
    v.steel(-44, -60, 24, -50)
    ang = math.atan2((st.YC - st.PF) / COS, (st.BR_X1 - st.BR_X0) / 2)
    for d in (-20, 20):
        v.line((d * math.sin(ang), -300 - d * math.cos(ang)), (500 + d * math.sin(ang), -300 + 500 * math.tan(ang) -
                                                               d * math.cos(ang)), "K-STEEL")
    for i in range(F["n_side"]):
        v.circle(-7 + 14 * (i % 2), -318 + 14 * i, 4, "K-BOLT")
    callouts(v, [(-100, 380, "hirsien päät (nurkkaulokkeet, olemassa)", "K-LOG"),
                 (0, 300, "1. vasa x 5674", "K-RAFTER"),
                 (-34, 0, "välikappale 48x98 + kiilat, kulmalevy\nhirteen 2 x ruuvi 8x120 (y 1350 ja 2850)", "K-FRAME"),
                 (250, -300 + 250 * math.tan(ang), "tuuliside 40x2 vasojen päällä ruoteiden alla", "K-STEEL"),
                 (0, -300, f"siteen pää: {F['n_side']} ankkurinaulaa 4,0x40, F_Ed = {KN(F['F_side'])} kN;\n"
                  "jokaisessa risteyksessä 2 naulaa", "K-BOLT")], colx, oy + 440)
    title("7.5  TUULISIDE JA 1. VASAN VÄLIKAPPALE 1:10", ox - 300, 1640, "pohja")


def sheet7():
    start_sheet()
    place((110, 1720, 1400, 2870), det_K5, 450, 2500, 830)
    place((1480, 1720, 2760, 2870), det_rod, 1950, 2150, 2420)
    place((2840, 1720, 4090, 2870), det_glasswall, 3250, 2250, 3450)
    place((110, 110, 1700, 1660), det_gable_door, 450, 700, 760)
    place((1780, 640, 3300, 1660), det_strap, 2050, 1100, 2700)
    place((3360, 640, 4090, 1660), notes, 2700, 560 + 380, ["#Hirsipäädyn vaakavoimat",
                            f"y-suunta: välikappaleille ja kannakkeille {KN(F['H_J'])} kN",
                            "takareunapalkki nurkkalevyllä E/J-hirsinurkkaan",
                            "(levy 6 mm, 4 ruuvia 8x120)",
                            "#Käyttöasteet (statiikkalaskelma, kohdat 8-9)",
                            f"K5 betoniruuvit {PCT('K5')} (tuotearvot oletus)",
                            f"vetotangon pää {PCT('T1')}, ylätuen ruuvit {PCT('H3')}",
                            f"välikappaleen kulmalevy {PCT('J4')}"], 700, center=False)
    finish_sheet(7, "Liitosdetaljit: lattia, jäykistys, lasitukset")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sheet5()
    sheet6()
    sheet7()
