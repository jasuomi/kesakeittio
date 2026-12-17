"""Kesäkeittiön statiikkalaskelma (rakennesuunnitelma), eurokoodit + Suomen kansalliset liitteet.

python skriptit/statiikka.py   ->  rakennesuunnitelma/statiikkalaskelma.md, rakenneselostus.md

Valittu vaihtoehto VE2A (26.11.2026). mitoita() tukee vielä VE1-geometriaa (ve="VE1"), mutta tulosteet
tehdään vain VE2A:lle.

Lähtötiedot, joita ei vielä tunneta, ovat OLETUKSET-sanakirjassa (varovaiset arvot). Kun tiedot tarkentuvat,
muutetaan arvot ja ajetaan skripti uudelleen. Geometria on kopioitu skriptistä build_kesakeittio.py
(sama origo ja korot) - jos piirustusten mitoitusta muutetaan, päivitä myös tämä.

Yksiköt laskennassa: N, mm, MPa (N/mm = kN/m). Taivutusmomentit taulukoissa kNm.
"""
import math
import os

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")         # pienet yhtälöryhmät: säikeistys vain hidastaa
import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT_DIR = os.path.join(ROOT, "rakennesuunnitelma")
PVM = "12.12.2026"

# ================================================================ OLETUKSET (tarkennetaan)
OLETUKSET = {
    # tunnus: (arvo, yksikkö, selite, peruste/tila)
    "sk": (2.5, "kN/m²", "lumikuorma maassa s_k", "Äänekoski (tilaajan tieto 11.12.2026), SFS-EN 1991-1-3 NA:n kartta"),
    "vb0": (21.0, "m/s", "tuulen perusnopeus v_b,0", "Suomen NA, mantereella 21 m/s"),
    "maasto": ("I", "", "maastoluokka", "suojainen lahti, avautuu pohjoiseen; pohjoistuuli veden yli (tilaajan tieto 12.12.2026)"),
    "KFI": (1.0, "", "kuormakerroin K_FI", "CC1 sallisi 0,9 - käytetty 1,0 (varmalla puolella)"),
    "g_katto": (0.25, "kN/m²", "katon omapaino (kate+ruoteet+vasat), lappeen pinta-alaa kohti",
                "valokate ~0,05; varaa raskaammalle katteelle"),
    "g_katto_min": (0.10, "kN/m²", "katon omapaino nostotarkastelussa", "kevyin valokate"),
    "cp_net": (-1.2, "", "katon nettopainekerroin, nosto (pääosa)", "OLETUS - avoin katos lasiseinän edessä"),
    "cp_net_rays": (-1.8, "", "nettopainekerroin, räystäsulokkeet", "OLETUS - alapinnan ylipaine + yläpinnan imu"),
    "cp_seina": (1.1, "", "seinän nettopainekerroin (ulko 0,8 + sisä 0,3)", "pilarien ja karmien taivutus"),
    "g_lattia": (0.30, "kN/m²", "lattian omapaino (kansi + runko)", ""),
    "q_lattia": (2.5, "kN/m²", "lattian hyötykuorma q_k", "luokka A, parvekkeita/terasseja vastaava 2,5"),
    "Q_lattia": (2.0, "kN", "lattian pistekuorma Q_k (50x50)", "luokka A"),
    "pohja": ("sorapatja + XPS + murske", "", "kesäkeittiön pohja (valmis)", "tilaajan tieto 26.11.2026: patja ja eriste ulottuvat riittävän kauas"),
    "z_murske": (-220, "mm", "murskepinnan korko (lattialaatan pinta ±0)", "tilaajan mittaus 11.12.2026 (ennen arvio -300)"),
    "t_murske": (150, "mm", "murske 0/32 eristeen päällä", "tilaajan tieto"),
    "t_xps": (100, "mm", "XPS-eriste (Finnfoam) sorapatjan päällä", "tilaajan tieto"),
    "sigma_Rd_xps": (90, "kPa", "XPS:n puristuskestävyys pitkäaikaiselle kuormalle, mitoitusarvo",
                     "Finnfoam F-300 (tilaajan tieto 26.11.); mitoitusarvo pitkäaikaiselle kuormalle, tarkistetaan valmistajan arvosta"),
    "b_jalka": (600, "mm", "T-anturapalkin jalan leveys (eristeen päällä, 50 mm murskeen alla)", "ehdotus"),
    "h_jalka": (100, "mm", "jalan korkeus", "ehdotus"),
    "b_varsi": (220, "mm", "T-anturapalkin varren leveys (näkyvä osa)", "ehdotus"),
    "h_varsi": (None, "mm", "varren korkeus (jalan yläpinnasta yläpintaan -0,130)", "johdettu murskepinnasta"),
    "B_harkko": (400, "mm", "lattian anturaharkko B x B x 100 upotettuna eristeen päälle", "ehdotus"),
    "t_hirsi": (150, "mm", "hirren paksuus päädyssä J", "tilaajan mittaus 11.12.2026; kannakkeiden kohdalla hirttä"),
    "hirsi_rhok": (320, "kg/m³", "hirren ominaistiheys (C18 vastaava)", "vanha hirsi, varmalla puolella"),
    "pilari_ala": (-100, "mm", "pilarin alapään korko (pilarikengän yläpinta)", "anturapalkin yläpinta -0,130"),
}


# varsi jalan yläpinnasta (eristeen pinta + jalka) varren yläpintaan -0,130
_zj1 = OLETUKSET["z_murske"][0] - OLETUKSET["t_murske"][0] + OLETUKSET["h_jalka"][0]
OLETUKSET["h_varsi"] = (-130 - _zj1, "mm", f"varren korkeus ({_zj1 / 1000:+.3f} ... -0,130)".replace(".", ","),
                        "johdettu murskepinnasta")


def O(k):
    return OLETUKSET[k][0]


# ================================================================ geometria (kuten build_kesakeittio.py)
SLAB_X1, TSLAB_Y1, WALL_J, LOG_END = 6305, 1675, 5465, 5630   # terassilaatta 840 x 1740 (mitattu 11.12.)
FACE_B, FACE_E, TERR_Y = -65, 4265, -735
MAIN_RIDGE, MAIN_T = 3300, 130
ALPHA = 22.5
TAN, COS = math.tan(math.radians(ALPHA)), math.cos(math.radians(ALPHA))
YC = 2100
KX1 = WALL_J + 4000
STRIP = 5 * 125
FY0, FY1 = FACE_B - STRIP, FACE_E                  # etulattia seinälinjasta 625
STRIP_X0 = 2430
P = 115
PF, PR = FACE_B + P / 2, FACE_E - P / 2
PU1, PU2 = (PF + YC) / 2, (PR + YC) / 2
PY_END = [PF, PU1, YC, PU2, PR]
GABLE_IN = 150                  # päätypilarit sisempänä lattian reunasta (päädyn liukuovet), kuten piirustuksissa
X_IN, X_OUT = SLAB_X1 + P / 2, KX1 - P / 2 - GABLE_IN
PX = [X_IN + i * (X_OUT - X_IN) / 3 for i in range(4)]
FRONT_IN = 150                  # VE2A: 1. etupilari sisempänä terassilaatan päädystä (ankkurien reunaetäisyys)
PXF2 = [X_IN + FRONT_IN, (X_IN + FRONT_IN + X_OUT) / 2, X_OUT]
K_RIDGE = MAIN_RIDGE - MAIN_T - 40
ROOF_BUILD = 25 + 25 + 98 / COS
EAVE_Y0, EAVE_Y1 = -600, 4800
PAATY_RAYS = 535                # päätyräystäs kolmion verhouksen pinnasta (kuten saunassa), otsalauta 22 mukana
RX0, RX1 = 5650, X_OUT + P / 2 + 92 + PAATY_RAYS - 22
EDGE_X0 = 5700
BR_X0, BR_X1 = RX0 + 24, X_OUT
RAFT_X = []
_x = RX1 - 24
while _x > RX0 + 300:
    RAFT_X.append(_x)
    _x -= 900
RAFT_X.append(RX0 + 24)
RAFT_X.sort()
CROSS_CC = 500
BRACKET_X = WALL_J + 50          # palkin tukipiste teräskannakkeella (hyllyn keskikohta)


def ktop(y):
    return K_RIDGE - abs(y - YC) * TAN


def beam_top(y):
    return ktop(y) - ROOF_BUILD + 30


def long_y(ve2):
    """pituuspalkit: etulattian etureuna + pilarilinjat"""
    return [FY0 + 24] + PY_END


def rafter_trib():
    xs = RAFT_X
    out = []
    for i, x in enumerate(xs):
        lo = RX0 if i == 0 else (xs[i - 1] + x) / 2
        hi = RX1 if i == len(xs) - 1 else (x + xs[i + 1]) / 2
        out.append((x, hi - lo))
    return out


# ================================================================ materiaalit
GM_SAHA, GM_GL, GM_LIITOS, GM0, GM2 = 1.4, 1.2, 1.3, 1.0, 1.25
KMOD = {("SC2", "keski"): 0.8, ("SC2", "lyhyt"): 0.9, ("SC3", "keski"): 0.65, ("SC3", "lyhyt"): 0.7}
KDEF = {"SC2": 0.8, "SC3": 2.0}
PSI0_S, PSI2_S, PSI0_W = 0.7, 0.2, 0.6
C24 = dict(nimi="C24", fm=24, fc0=21, fc90=2.5, fv=4.0, E=11000, E05=7400, rho=350, gM=GM_SAHA, kh_ref=150, kh_exp=0.2,
           kh_max=1.3)
GL30 = dict(nimi="GL30c", fm=30, fc0=24.5, fc90=2.5, fv=3.5, E=13000, E05=10800, rho=390, gM=GM_GL, kh_ref=600,
            kh_exp=0.1, kh_max=1.1)
KCR = 0.67


def kh(mat, h):
    return min((mat["kh_ref"] / h) ** mat["kh_exp"], mat["kh_max"]) if h < mat["kh_ref"] else 1.0


def fd(mat, key, sc="SC2", dur="keski"):
    return KMOD[(sc, dur)] * mat[key] / mat["gM"]


class Sec:  # noqa: E302
    def __init__(self, nimi, b, h, mat, n=1, sc="SC2"):
        self.nimi, self.b1, self.h, self.mat, self.n, self.sc = nimi, b, h, mat, n, sc
        self.b = b * n
        self.A = self.b * h
        self.W = self.b * h ** 2 / 6
        self.I = self.b * h ** 3 / 12
        self.EI = mat["E"] * self.I
        self.g = self.A * 1e-6 * 5.0       # kN/m, tilavuuspaino 5 kN/m³


PALKKI = Sec("GL30c 90x225", 90, 225, GL30)          # valittu 24.11.2026 (luonnoksessa oli 2x48x198 C24)


# ================================================================ laskentaraportti
class Raportti:
    def __init__(self):
        self.rivit, self.tarkistukset = [], []

    def __call__(self, s=""):
        self.rivit.append(s)

    def taulu(self, otsikot, rivit):
        self(f"| {' | '.join(otsikot)} |")
        self("|" + "---|" * len(otsikot))
        for r in rivit:
            self(f"| {' | '.join(str(c) for c in r)} |")
        self()

    def tarkista(self, tunnus, kohde, ed, rd, yks, huom=""):
        ka = ed / rd if rd else float("inf")
        self.tarkistukset.append(dict(tunnus=tunnus, kohde=kohde, ed=ed, rd=rd, yks=yks, ka=ka, huom=huom))
        tila = "OK" if ka <= 1.0 else "**EI RIITÄ**"
        self(f"- {kohde}: {fmt(ed)} / {fmt(rd)} {yks} = **{ka * 100:.0f} %** {tila}" + (f" ({huom})" if huom else ""))
        return ka


def fmt(v):
    a = abs(v)
    if a >= 100:
        return f"{v:.0f}"
    if a >= 10:
        return f"{v:.1f}"
    return f"{v:.2f}"


# ================================================================ palkkiratkaisija (FEM, Euler-Bernoulli)
def ratkaise(x0, x1, tuet, EI, P=(), q=()):
    """Jatkuva palkki nivelellisillä tuilla. P = [(x, F)], q = [(a, b, w)], kuormat alaspäin positiivisia (N, N/mm).
    Palauttaa x, M (kenttämomentti +), V, w (taipuma alas +), R {tuki: ylöspäin}."""
    pts = set(np.round(np.linspace(x0, x1, max(2, int((x1 - x0) / 40) + 1)), 3))
    pts |= {round(s, 3) for s in tuet} | {round(p[0], 3) for p in P}
    for a, b, _ in q:
        pts |= {round(max(a, x0), 3), round(min(b, x1), 3)}
    xs = np.array(sorted(v for v in pts if x0 - 1e-6 <= v <= x1 + 1e-6))
    n = len(xs)
    K = np.zeros((2 * n, 2 * n))
    F = np.zeros(2 * n)
    for e in range(n - 1):
        L = xs[e + 1] - xs[e]
        k = EI / L ** 3 * np.array([[12, 6 * L, -12, 6 * L], [6 * L, 4 * L * L, -6 * L, 2 * L * L],
                                    [-12, -6 * L, 12, -6 * L], [6 * L, 2 * L * L, -6 * L, 4 * L * L]])
        idx = [2 * e, 2 * e + 1, 2 * e + 2, 2 * e + 3]
        K[np.ix_(idx, idx)] += k
        xm = (xs[e] + xs[e + 1]) / 2
        w = sum(wi for a, b, wi in q if a <= xm <= b)
        F[idx] += w * np.array([L / 2, L * L / 12, L / 2, -L * L / 12])
    idx_of = {round(v, 3): i for i, v in enumerate(xs)}
    for xp, Fp in P:
        F[2 * idx_of[round(xp, 3)]] += Fp
    fixed = [2 * idx_of[round(s, 3)] for s in tuet]
    free = [i for i in range(2 * n) if i not in fixed]
    u = np.zeros(2 * n)
    u[free] = np.linalg.solve(K[np.ix_(free, free)], F[free])
    R_up = (F - K @ u)[fixed]
    R = {s: r for s, r in zip(tuet, R_up)}
    # sisäiset voimat statiikasta
    M = np.zeros(n)
    VL, VR = np.zeros(n), np.zeros(n)
    for i, x in enumerate(xs):
        m = sum(r * (x - s) for s, r in R.items() if s < x) - sum(Fp * (x - xp) for xp, Fp in P if xp < x)
        vl = sum(r for s, r in R.items() if s < x - 1e-6) - sum(Fp for xp, Fp in P if xp < x - 1e-6)
        vr = sum(r for s, r in R.items() if s < x + 1e-6) - sum(Fp for xp, Fp in P if xp < x + 1e-6)
        for a, b, w in q:
            if x > a:
                bb = min(b, x)
                m -= w * ((x - a) ** 2 - (x - bb) ** 2) / 2
                vl -= w * (bb - a)
                vr -= w * (bb - a)
        M[i], VL[i], VR[i] = m, vl, vr
    V = np.maximum(np.abs(VL), np.abs(VR))
    return dict(x=xs, M=M, V=V, w=u[0::2], R=R)


def _testaa():
    L, q, EI = 4000.0, 2.0, 1e12
    r = ratkaise(0, L, [0, L], EI, q=[(0, L, q)])
    assert abs(r["R"][0] - q * L / 2) < 1e-6 * q * L
    assert abs(r["M"].max() - q * L * L / 8) < 1e-3 * q * L * L
    assert abs(r["w"].max() - 5 * q * L ** 4 / (384 * EI)) < 1e-3 * r["w"].max()
    r = ratkaise(0, L, [0, L / 2, L], EI, P=[(L / 4, 1000.0)])
    assert abs(r["R"][0] - 1000 * 13 / 32) < 1e-3 * 1000


_testaa()


def segmentit(x0, x1, tuet):
    rajat = [x0] + sorted(tuet) + [x1]
    return [(a, b) for a, b in zip(rajat, rajat[1:]) if b - a > 1]


def verho(x0, x1, tuet, EI, kuormat):
    """kuormat(maski_fn) -> (P, q). Käydään läpi kaikki kenttäkuormitusyhdistelmät (2^segmentit).
    Palauttaa verhokäyrän: Mmax, Mmin, Vmax, Rmax{}, Rmin{}, wmax (taulukko x:n mukaan)."""
    segs = segmentit(x0, x1, tuet)
    out = None
    for mask in range(2 ** len(segs)):
        def mukana(x, m=mask):
            for i, (a, b) in enumerate(segs):
                if a - 1e-6 <= x <= b + 1e-6:
                    return bool(m >> i & 1)
            return False
        Pl, ql = kuormat(mukana)
        r = ratkaise(x0, x1, tuet, EI, Pl, ql)
        if out is None:
            out = dict(x=r["x"], Mmax=r["M"].copy(), Mmin=r["M"].copy(), V=r["V"].copy(), w=r["w"].copy(),
                       wmin=r["w"].copy(), Rmax=dict(r["R"]), Rmin=dict(r["R"]))
        else:
            out["Mmax"] = np.maximum(out["Mmax"], r["M"])
            out["Mmin"] = np.minimum(out["Mmin"], r["M"])
            out["V"] = np.maximum(out["V"], r["V"])
            out["w"] = np.maximum(out["w"], r["w"])
            out["wmin"] = np.minimum(out["wmin"], r["w"])
            for s in tuet:
                out["Rmax"][s] = max(out["Rmax"][s], r["R"][s])
                out["Rmin"][s] = min(out["Rmin"][s], r["R"][s])
    return out


def wmax_valilla(res, a, b, key="w"):
    m = (res["x"] >= a - 1e-6) & (res["x"] <= b + 1e-6)
    return np.abs(res[key][m]).max() if m.any() else 0.0


# ================================================================ kuormat
def tuulen_nopeuspaine(z_m):
    z0, zmin = {"0": (0.003, 1), "I": (0.01, 1), "II": (0.05, 2), "III": (0.3, 5), "IV": (1.0, 10)}[O("maasto")]
    z = max(z_m, zmin)
    kr = 0.19 * (z0 / 0.05) ** 0.07
    cr = kr * math.log(z / z0)
    vm = cr * O("vb0")
    Iv = 1 / math.log(z / z0)
    return (1 + 7 * Iv) * 0.5 * 1.25 * vm ** 2 / 1000, dict(z0=z0, kr=kr, cr=cr, vm=vm, Iv=Iv, z=z)


class Kuormat:
    def __init__(self, sk):
        self.sk = sk
        self.mu = 0.8                                         # 0..30 astetta
        self.s = self.mu * sk                                 # vaakaprojektiota kohti
        self.KFI = O("KFI")
        self.gG, self.gQ = 1.15 * self.KFI, 1.5 * self.KFI    # STR-yhdistely 6.10b (FI)
        self.gGmax = 1.35 * self.KFI
        self.z = (K_RIDGE + 300) / 1000
        self.qp, self.tuuli = tuulen_nopeuspaine(self.z)
        self.g_h = O("g_katto") / COS                         # vaakaprojektiota kohti
        self.gmin_h = O("g_katto_min") / COS
        self.w_up = -O("cp_net") * self.qp                    # nosto, kN/m² (vaakaprojektio ~ normaali)
        self.w_up_rays = -O("cp_net_rays") * self.qp
        self.w_seina = O("cp_seina") * self.qp


# ================================================================ mitoitus, yksi vaihtoehto
def mitoita(ve, sk, rap=None, palkki_sec=None):
    ve2 = ve == "VE2"
    r = rap or Raportti()
    k = Kuormat(sk)
    tulos = {}

    # ------------------------------------------------ 1 kuormat
    r(f"# Statiikkalaskelma – kesäkeittiö {'VE2A' if ve2 else ve}")
    r()
    r(f"Laadittu {PVM} skriptillä `skriptit/statiikka.py`. Laskelma perustuu eurokoodeihin (SFS-EN 1990, "
      "1991-1-1/-3/-4, 1995-1-1, 1993-1-1/-8, 1997-1) ja Suomen kansallisiin liitteisiin. Laskelma on "
      "tarkastettu 12.12.2026 (suunnittelija). Tuotekohtaiset arvot (ankkurit, betoniruuvit, valokate, "
      "liukuovet) on merkitty oletuksiksi ja tarkennetaan tuotevalinnan yhteydessä.")
    r()
    r(f"Vaihtoehto {'VE2A' if ve2 else ve}: " + ("lasitettu etusivu pilarilinjassa, etureunassa 4 pilaria (jako 1016)." if not ve2 else
                              "lasiseinä välipalkin alla (y 1046), edessä avoin katos, etureunassa 3 pilaria "
                              f"(jako {PXF2[1] - PXF2[0]:.0f}), terassi katkaistu lasiseinän kohdalta."))
    r()
    r("## 1 Kuormat")
    r()
    r(f"- Seuraamusluokka CC1, K_FI = {k.KFI:.1f}. Murtorajatila: max(1,35·K_FI·G ; K_FI·(1,15·G + 1,5·Q)), "
      f"nosto 0,9·G – 1,5·W. ψ0 lumi {PSI0_S}, ψ2 lumi {PSI2_S}, ψ0 tuuli {PSI0_W}.")
    r(f"- Lumi: s_k = {sk:.2f} kN/m², μ1 = 0,8 (α = 22,5°), C_e = C_t = 1 → **s = {k.s:.2f} kN/m²** vaakaprojektiota "
      "kohti. Lumen kinostuminen keittiökaton ja päärakennuksen katon liitoksessa jätetty huomiotta (tasoero "
      "≈ 0,17 m, lappeet samansuuntaiset; lumi ei liu'u päärakennuksen katolta keittiökatolle).")
    t = k.tuuli
    r(f"- Tuuli: v_b = {O('vb0'):.0f} m/s, maastoluokka {O('maasto')} (z0 = {t['z0']} m), z = {t['z']:.2f} m → "
      f"c_r = {t['cr']:.3f}, v_m = {t['vm']:.1f} m/s, I_v = {t['Iv']:.3f}, **q_p = {k.qp:.2f} kN/m²**.")
    r(f"  - Katon nosto: c_p,net = {O('cp_net')} → {k.w_up:.2f} kN/m²; räystäsulokkeet c_p,net = "
      f"{O('cp_net_rays')} → {k.w_up_rays:.2f} kN/m².")
    r(f"  - Seinät (pilarit, karmit): c_pe + c_pi = {O('cp_seina')} → {k.w_seina:.2f} kN/m².")
    r(f"- Katon omapaino {O('g_katto'):.2f} kN/m² lappeelle = {k.g_h:.3f} kN/m² vaakaprojektiolle; nostossa "
      f"{O('g_katto_min'):.2f} kN/m². Palkkien ja pilarien omapaino lisätty erikseen (5 kN/m³).")
    r(f"- Lattia: g = {O('g_lattia')} kN/m², q_k = {O('q_lattia')} kN/m², Q_k = {O('Q_lattia')} kN. "
      "Raskaita varusteita (tulisija, pizzauuni) ei ole huomioitu – mitoitetaan erikseen, kun ne tiedetään.")
    r("- Käyttöluokat: katto, pilarit ja palkit SC2 (katettu); lattiarunko ja kansi SC3 (kyllästetty). "
      "Lumi keskipitkäaikainen, tuuli lyhytaikainen kuorma.")
    r()

    # ------------------------------------------------ 2 ruoteet
    r("## 2 Ruoteet (vasaväli 900)")
    r()
    r("Ruodejako riippuu valokatteesta (valmistajan ohje). Ruode on jatkuva usean vasan yli; kuorma katon "
      "normaalin suunnassa q = (γG·g·cosα + γQ·s·cos²α)·c. Taulukossa suurin sallittu ruodejako c, kun "
      "M = 0,107·q·L² (jatkuva palkki) ja SC2:")
    r()
    rivit = []
    for nimi, b, h in (("rima 25x50 pystyssä", 25, 50), ("lauta 22x100 lappeellaan", 100, 22),
                       ("rima 32x50 pystyssä", 32, 50), ("48x48", 48, 48)):
        s_ = Sec(nimi, b, h, C24)
        fm = fd(C24, "fm") * kh(C24, h)
        Mrd = fm * s_.W
        q_per_c = (k.gG * O("g_katto") * COS + k.gQ * k.s * COS ** 2) / 1000      # N/mm per mm jakoa
        cmax = Mrd / (0.107 * q_per_c * 900 ** 2)
        rivit.append((nimi, f"{s_.W:.0f}", f"{fm:.1f}", f"{cmax:.0f}"))
    r.taulu(["ruode", "W mm³", "f_m,d MPa", "suurin jako c mm"], rivit)
    tulos["ruoteet"] = rivit

    # ------------------------------------------------ 3 vasat
    vasa = Sec("vasa 48x98", 48, 98, C24)
    c = 900.0
    r("## 3 Vasat 48x98 C24 k900")
    r()
    r(f"Vasa on jatkuva räystäältä harjalle: tuet reunapalkki y = {PF:.0f}, välipalkki y = {PU1:.0f}, "
      f"harjapalkki y = {YC:.0f}; räystäsuloke {PF - EAVE_Y0:.0f} mm (vaakaprojektio). Lasketaan vaakaprojektiolla "
      "(pystykuormien momentit samat); taipuma kohtisuoraan lapetta EI·cos²α.")
    r()
    x0v, x1v, tuet_v = EAVE_Y0, YC, [PF, PU1, YC]

    def vasa_kuormat(gk, sk_, cc):
        def f(mukana):
            q = [(x0v, x1v, gk * cc / 1000)]
            for a, b in segmentit(x0v, x1v, tuet_v):
                if mukana((a + b) / 2):
                    q.append((a, b, sk_ * cc / 1000))
            return [], q
        return f

    EIv = vasa.EI * COS ** 2
    uls = verho(x0v, x1v, tuet_v, vasa.EI, vasa_kuormat(k.gG * k.g_h, k.gQ * k.s, c))
    uls135 = verho(x0v, x1v, tuet_v, vasa.EI, vasa_kuormat(k.gGmax * k.g_h, 0, c))
    Md = max(np.abs(uls["Mmax"]).max(), np.abs(uls["Mmin"]).max(), np.abs(uls135["Mmin"]).max())
    Vd = uls["V"].max()
    fm = fd(C24, "fm") * kh(C24, vasa.h)
    r(f"Kuorma: γG·g = {k.gG * k.g_h * c / 1000:.2f} kN/m, γQ·s = {k.gQ * k.s * c / 1000:.2f} kN/m "
      "(kenttäkuormitus kaikilla yhdistelmillä).")
    r()
    tulos["vasa_M"] = r.tarkista("V1", "vasa, taivutus", Md / vasa.W, fm, "MPa",
                                 f"M_Ed = {Md / 1e6:.2f} kNm")
    tau = 1.5 * Vd / (KCR * vasa.A)
    r.tarkista("V2", "vasa, leikkaus", tau, fd(C24, "fv"), "MPa", f"V_Ed = {Vd / 1000:.2f} kN")
    # nosto
    upl = ratkaise(x0v, x1v, tuet_v, vasa.EI, q=[(x0v, x1v, (0.9 * k.gmin_h) * c / 1000),
                                                 (x0v, PF, -k.gQ * k.w_up_rays * c / 1000),
                                                 (PF, x1v, -k.gQ * k.w_up * c / 1000)])
    Mup = np.abs(upl["M"]).max()
    r.tarkista("V3", "vasa, taivutus nostossa (tuuli, SC2 lyhyt)", Mup / vasa.W,
               fd(C24, "fm", dur="lyhyt") * kh(C24, vasa.h), "MPa", f"M_Ed = {Mup / 1e6:.2f} kNm")
    # taipuma
    sG = ratkaise(x0v, x1v, tuet_v, EIv, q=[(x0v, x1v, k.g_h * c / 1000)])
    sS = verho(x0v, x1v, tuet_v, EIv, vasa_kuormat(0, k.s, c))
    for nimi, a, b, L in (("kenttä", PF, PU1, (PU1 - PF) / COS), ("räystäsuloke", x0v, PF, 2 * (PF - x0v) / COS)):
        wG = wmax_valilla(sG, a, b)
        wS = wmax_valilla(sS, a, b)
        wfin = wG * (1 + KDEF["SC2"]) + wS * (1 + PSI2_S * KDEF["SC2"])
        r.tarkista("V4", f"vasa, taipuma w_fin, {nimi}", wfin, L / 300, "mm", "raja L/300 (ulokkeella 2L/300)")
    # tukireaktiot metriä kohti (palkkeja varten)
    reak = {}
    for nimi, gk, sk_ in (("G", k.g_h, 0), ("Gmin", k.gmin_h, 0)):
        rr = ratkaise(x0v, x1v, tuet_v, vasa.EI, q=[(x0v, x1v, gk)])
        reak[nimi] = rr["R"]
    sv = verho(x0v, x1v, tuet_v, vasa.EI, vasa_kuormat(0, k.s, 1000))
    reak["Smax"] = sv["Rmax"]
    reak["Sfull"] = ratkaise(x0v, x1v, tuet_v, vasa.EI, q=[(x0v, x1v, k.s)])["R"]
    rw = ratkaise(x0v, x1v, tuet_v, vasa.EI, q=[(x0v, PF, k.w_up_rays), (PF, x1v, k.w_up)])
    reak["W"] = rw["R"]
    reak = {nm: {s_: v / 1000 for s_, v in d.items()} for nm, d in reak.items()}   # 1 m kaista -> N/mm = kN/m
    r()
    r("Vasojen tukireaktiot metriä kohti (kN/m), joista palkkien pistekuormat = reaktio × vasan kuormitusleveys:")
    r()
    r.taulu(["tuki", "G", "S (max kenttäkuormitus)", "W nosto (ylös)"],
            [(n, f"{reak['G'][s]:.2f}", f"{reak['Smax'][s]:.2f}", f"{reak['W'][s]:.2f}")
             for n, s in (("reunapalkki", PF), ("välipalkki", PU1), ("harjapalkki (yksi lape)", YC))])
    # vasan ja palkin liitos (nosto)
    trib_max = max(t for _, t in rafter_trib())
    F_anc = {nm: (k.gQ * reak["W"][s] - 0.9 * reak["Gmin"][s]) * trib_max / 1000 for nm, s in
             (("reunapalkki", PF), ("välipalkki", PU1), ("harjapalkki", YC))}
    tulos["F_vasa_ankkuri"] = F_anc
    r()

    # ------------------------------------------------ 4 väli- ja harjapalkit
    trib = rafter_trib()
    palkki = palkki_sec or PALKKI
    r(f"## 4 Väli- ja harjapalkit {palkki.nimi}")
    r()
    x0p, x1p = WALL_J, RX1 - 48
    tuet_p = [BRACKET_X, X_OUT]
    r(f"Tuet: teräskannake hirsipäädyssä x = {BRACKET_X:.0f} ja päätypilari x = {X_OUT:.1f} (jänne "
      f"{X_OUT - BRACKET_X:.0f}), uloke päätyräystääseen {x1p - X_OUT:.0f}. Kuormat vasoilta pistekuormina "
      f"(x: kuormitusleveys): " + ", ".join(f"{x:.0f}: {t:.0f}" for x, t in trib) + ".")
    r()

    def palkki_kuormat(rG, rS, gamG, gamS, oma):
        def f(mukana):
            Pl = []
            for x, tw in trib:
                xx = min(max(x, x0p), x1p)
                Pl.append((xx, (gamG * rG + (gamS * rS if mukana(xx) else 0)) * tw))
            return Pl, [(x0p, x1p, gamG * oma)]
        return f

    taipumat = {}
    for nimi, ys, kerr in (("välipalkki", PU1, 1), ("harjapalkki", YC, 2)):
        rG, rS = reak["G"][ys] * kerr, reak["Smax"][ys] * kerr
        e = verho(x0p, x1p, tuet_p, palkki.EI, palkki_kuormat(rG, rS, k.gG, k.gQ, palkki.g))
        Md = max(e["Mmax"].max(), -e["Mmin"].min())
        Vd = e["V"].max()
        Rd_ = e["Rmax"]
        fm = fd(palkki.mat, "fm") * kh(palkki.mat, palkki.h)
        r(f"**{nimi.capitalize()}** (vasoilta {'molemmilta lappeilta' if kerr == 2 else 'yhdeltä lappeelta'}: "
          f"g = {rG:.2f} kN/m, s = {rS:.2f} kN/m kuormitusleveydelle):")
        r()
        r.tarkista("P1", f"{nimi}, taivutus (yläreuna tuettu vasoilla k900, k_crit = 1)", Md / palkki.W, fm, "MPa",
                   f"M_Ed = {Md / 1e6:.2f} kNm")
        r.tarkista("P2", f"{nimi}, leikkaus", 1.5 * Vd / (KCR * palkki.A), fd(palkki.mat, "fv"), "MPa",
                   f"V_Ed = {Vd / 1000:.2f} kN")
        # nosto ja kiepahdus (alareuna puristettu)
        rW = reak["W"][ys] * kerr
        rGm = reak["Gmin"][ys] * kerr
        up = ratkaise(x0p, x1p, tuet_p, palkki.EI,
                      [(min(max(x, x0p), x1p), (0.9 * rGm - k.gQ * rW) * tw) for x, tw in trib],
                      [(x0p, x1p, 0.9 * palkki.g)])
        Mup = -up["M"].min()
        lef = X_OUT - BRACKET_X
        scrit = 0.78 * palkki.b1 ** 2 * palkki.mat["E05"] / (palkki.h * lef)
        lrel = math.sqrt(palkki.mat["fm"] / scrit)
        kcrit = 1 if lrel <= 0.75 else (1.56 - 0.75 * lrel if lrel <= 1.4 else 1 / lrel ** 2)
        r.tarkista("P3", f"{nimi}, nosto, alareuna tukematon (λ_rel,m = {lrel:.2f}, k_crit = {kcrit:.2f})",
                   Mup / palkki.W, kcrit * fd(palkki.mat, "fm", dur="lyhyt") * kh(palkki.mat, palkki.h), "MPa",
                   f"M_Ed = {Mup / 1e6:.2f} kNm")
        # puristus syitä vastaan pilarin päällä ja kannakkeen hyllyllä
        Rp = Rd_[X_OUT]
        r.tarkista("P4", f"{nimi}, tukipaine pilarin päällä (l_ef = 115+30)", Rp / (palkki.b * (115 + 30)),
                   fd(palkki.mat, "fc90"), "MPa", f"R = {Rp / 1000:.1f} kN")
        Rj = Rd_[BRACKET_X]
        lhylly = max(100.0, Rj / (palkki.b * fd(palkki.mat, "fc90")) - 30)
        r.tarkista("P5", f"{nimi}, tukipaine kannakkeen hyllyllä (hylly {lhylly:.0f} mm)",
                   Rj / (palkki.b * (lhylly + 30)), fd(palkki.mat, "fc90"), "MPa", f"R = {Rj / 1000:.1f} kN")
        # taipuma
        sG = ratkaise(x0p, x1p, tuet_p, palkki.EI, [(min(max(x, x0p), x1p), reak["G"][ys] * kerr * tw)
                                                    for x, tw in trib], [(x0p, x1p, palkki.g)])
        sS = verho(x0p, x1p, tuet_p, palkki.EI, palkki_kuormat(0, rS, 0, 1, 0))
        wG, wS = wmax_valilla(sG, BRACKET_X, X_OUT), wmax_valilla(sS, BRACKET_X, X_OUT)
        wfin = wG * (1 + KDEF["SC2"]) + wS * (1 + PSI2_S * KDEF["SC2"])
        r.tarkista("P6", f"{nimi}, taipuma w_fin", wfin, lef / 300, "mm",
                   f"w_inst,G = {wG:.1f}, w_inst,S = {wS:.1f} mm, raja L/300")
        taipumat[nimi] = dict(wG=wG, wS=wS, wfin=wfin, wliike=wfin - wG)
        r()
        tulos[nimi] = dict(R_J=Rj, R_pil=Rp, R_J_up=-up["R"][BRACKET_X], R_pil_up=-up["R"][X_OUT],
                           G_J=sG["R"][BRACKET_X], G_pil=sG["R"][X_OUT])
    # korjausvaihtoehdot
    r("**Palkkivaihtoehdot** (sama laskenta, suurin käyttöaste väli-/harjapalkista; yläpinnan korko pysyy, "
      "korkeampi palkki laskee alapintaa):")
    r()
    rivit = []
    for nimi_v, sec in (("2x48x198 C24 (alkup. luonnos)", Sec("", 48, 198, C24, n=2)),
                        ("2x48x223 C24", Sec("", 48, 223, C24, n=2)),
                        ("3x48x198 C24", Sec("", 48, 198, C24, n=3)), ("GL30c 90x225 (valittu)", Sec("", 90, 225, GL30)),
                        ("GL30c 115x225", Sec("", 115, 225, GL30))):
        kam, kaw, wl = 0, 0, 0
        for nimi, ys, kerr in (("välipalkki", PU1, 1), ("harjapalkki", YC, 2)):
            rG, rS = reak["G"][ys] * kerr, reak["Smax"][ys] * kerr
            e = verho(x0p, x1p, tuet_p, sec.EI, palkki_kuormat(rG, rS, k.gG, k.gQ, sec.g))
            Md = max(e["Mmax"].max(), -e["Mmin"].min())
            kam = max(kam, Md / sec.W / (fd(sec.mat, "fm") * kh(sec.mat, sec.h)))
            sG = ratkaise(x0p, x1p, tuet_p, sec.EI, [(min(max(x, x0p), x1p), rG * tw) for x, tw in trib],
                          [(x0p, x1p, sec.g)])
            sS = verho(x0p, x1p, tuet_p, sec.EI, palkki_kuormat(0, rS, 0, 1, 0))
            wG, wS = wmax_valilla(sG, BRACKET_X, X_OUT), wmax_valilla(sS, BRACKET_X, X_OUT)
            wfin = wG * (1 + KDEF["SC2"]) + wS * (1 + PSI2_S * KDEF["SC2"])
            kaw = max(kaw, wfin / ((X_OUT - BRACKET_X) / 300))
            if nimi == "välipalkki":
                wl = wfin - wG
        rivit.append((nimi_v, f"{kam * 100:.0f} %", f"{kaw * 100:.0f} %", f"{wl:.0f}", f"{sec.h - 198:.0f}",
                       "OK" if max(kam, kaw) <= 1 else "ei riitä"))
    r.taulu(["palkki", "taivutus KA", "taipuma KA", "välipalkin liike w_fin–w_G mm", "alapinta alempana mm", "tila"], rivit)
    tulos["palkkivaihtoehdot"] = rivit
    if ve2:
        w = taipumat["välipalkki"]
        r(f"VE2: lasiseinä on välipalkin alla. Lasiseinän yläliitokseen tarvitaan liikevara, joka kattaa palkin "
          f"taipuman lasiseinän asennuksen jälkeen: w_S + viruma ≈ {w['wfin'] - w['wG']:.0f} mm → **liikevara "
          f"≥ {math.ceil((w['wfin'] - w['wG'] + 3) / 5) * 5:.0f} mm** (karmin yläpää liukuvaksi, tiivistys "
          "joustavalla nauhalla). Ovikiskon on sallittava sama liike.")
        r()
    tulos["taipumat"] = taipumat

    # ------------------------------------------------ 5 reunapalkit
    r("## 5 Reunapalkit 48x123 C24")
    r()
    reuna = Sec("48x123", 48, 123, C24)
    x0r, x1r = EDGE_X0, RX1 - 48
    trib_r = [(min(x, x1r), t) for x, t in trib if x >= x0r]
    PXF = PX if not ve2 else PXF2
    r(f"Palkki on yhtenäinen x {x0r}…{x1r:.0f}, tuet pilareilla; alkupää (x {x0r}) ei ole pystysuunnassa tuettu "
      "(nurkkalevy siirtää vain vaakavoimia). Vasa x = 5674 tukeutuu hirsien päihin.")
    r()
    reunat = {"takareuna": PX, "etureuna": PXF}
    for nimi, tuet_r in reunat.items():
        rG, rS = reak["G"][PF], reak["Smax"][PF]

        def rk(mukana, gamG=k.gG, gamS=k.gQ, rG=rG, rS=rS):
            return ([(x, (gamG * rG + (gamS * rS if mukana(x) else 0)) * tw) for x, tw in trib_r],
                    [(x0r, x1r, gamG * reuna.g)])
        e = verho(x0r, x1r, tuet_r, reuna.EI, rk)
        Md = max(e["Mmax"].max(), -e["Mmin"].min())
        Vd = e["V"].max()
        jako = tuet_r[1] - tuet_r[0]
        fm = fd(C24, "fm") * kh(C24, reuna.h)
        r(f"**{nimi.capitalize()}**, pilarijako {jako:.0f}:")
        r()
        r.tarkista("R1", f"{nimi}palkki, taivutus", Md / reuna.W, fm, "MPa", f"M_Ed = {Md / 1e6:.2f} kNm")
        r.tarkista("R2", f"{nimi}palkki, leikkaus", 1.5 * Vd / (KCR * reuna.A), fd(C24, "fv"), "MPa",
                   f"V_Ed = {Vd / 1000:.2f} kN")
        Rmax = max(e["Rmax"].values())
        r.tarkista("R3", f"{nimi}palkki, tukipaine pilarin päällä", Rmax / (reuna.b * (115 + 30)), fd(C24, "fc90"),
                   "MPa", f"R = {Rmax / 1000:.1f} kN")
        sG = ratkaise(x0r, x1r, tuet_r, reuna.EI, [(x, rG * tw) for x, tw in trib_r], [(x0r, x1r, reuna.g)])
        sS = verho(x0r, x1r, tuet_r, reuna.EI, lambda m, rS=rS: ([(x, rS * tw if m(x) else 0) for x, tw in trib_r],
                                                                  []))
        wG = max(wmax_valilla(sG, a, b) for a, b in zip(tuet_r, tuet_r[1:]))
        wS = max(wmax_valilla(sS, a, b) for a, b in zip(tuet_r, tuet_r[1:]))
        wfin = wG * (1 + KDEF["SC2"]) + wS * (1 + PSI2_S * KDEF["SC2"])
        r.tarkista("R4", f"{nimi}palkki, taipuma w_fin", wfin, jako / 300, "mm", "raja L/300")
        if nimi == "etureuna" and not ve2 or nimi == "takareuna":
            r.tarkista("R5", f"{nimi}palkki, lumen taipuma lasituksen/oven yläpuolella", wS, min(jako / 500, 5.0),
                       "mm", "raja min(L/500; 5 mm)")
        wuk = wmax_valilla(sG, tuet_r[-1], x1r)
        up = ratkaise(x0r, x1r, tuet_r, reuna.EI,
                      [(x, (0.9 * reak["Gmin"][PF] - k.gQ * reak["W"][PF]) * tw) for x, tw in trib_r],
                      [(x0r, x1r, 0.9 * reuna.g)])
        tulos[nimi] = dict(R=e["Rmax"], R_up={s: -v for s, v in up["R"].items()}, G=sG["R"])
        r()
        _ = wuk

    # ------------------------------------------------ 6 pilarit
    r("## 6 Pilarit liimapuu GL30c 115x115")
    r()
    pil = Sec("115x115", 115, 115, GL30)
    pb = O("pilari_ala")
    r(f"Pilarit nivelelliset molemmista päistä, nurjahduspituus = pilarin pituus (alapää {pb:+.0f}, yläpää palkin "
      "alapinta). Yläpää tuettu kattolevyn ja tuulisiteiden kautta. Tuuli pilariin lasituksen/seinän "
      "kuormitusleveydeltä. Yhdistelyt: (a) 1,15G + 1,5S + 1,5·0,6W (keski­pitkä kmod 0,8 varmalla puolella), "
      "(b) 1,15G + 1,5·0,7S + 1,5W (lyhyt, kmod 0,9).")
    r()
    lasi_paaty = [True, True, True, True] if not ve2 else [False, True, True, True]   # päädyn välit 0..3
    pilarit = []
    for x in PX:
        pilarit.append((f"takareuna x {x:.0f}", x, PR, "takareuna", PX[1] - PX[0]))
    for x in PXF:
        if ve2:
            leveys = 2.0 * P / O("cp_seina")      # avoin katos: tuuli vain pilariin, c_f ≈ 2,0
        else:
            leveys = (PXF[1] - PXF[0])
        pilarit.append((f"etureuna x {x:.0f}", x, PF, "etureuna", leveys))
    for i, y in enumerate(PY_END[1:-1], start=1):
        lev = sum((PY_END[j + 1] - PY_END[j]) / 2 for j in (i - 1, i) if lasi_paaty[j])
        lahde = "välipalkki" if y != YC else "harjapalkki"
        pilarit.append((f"pääty y {y:.0f} ({lahde})", X_OUT, y, lahde, lev))
    rivit = []
    pil_max = {}
    for nimi, x, y, lahde, lev in pilarit:
        ylapaa = beam_top(y) - (123 if lahde in ("takareuna", "etureuna") else palkki.h)
        L = ylapaa - pb
        if lahde in ("takareuna", "etureuna"):
            R = tulos[lahde]["R"][x]
            Rup = tulos[lahde]["R_up"][x]
            G = tulos[lahde]["G"][x]
        else:
            R = tulos[lahde]["R_pil"]
            Rup = tulos[lahde]["R_pil_up"]
            G = tulos[lahde]["G_pil"]
        # kulmapilarit päädyssä: myös päätyseinän kuormitusleveys tuulelle
        if x == X_OUT and lahde in ("takareuna", "etureuna"):
            j = 0 if lahde == "etureuna" else 3
            lev = max(lev, 0) + ((PY_END[1] - PY_END[0]) / 2 if lasi_paaty[j] else 0)
        S_part = (R - k.gG * G) / k.gQ if R > k.gG * G else 0
        Ng = G + pil.g * L / 1000
        N_a = k.gG * Ng + k.gQ * S_part
        N_b = k.gG * Ng + k.gQ * PSI0_S * S_part
        qw = k.w_seina * lev / 1000                                   # N/mm
        M_a = k.gQ * PSI0_W * qw * L ** 2 / 8
        M_b = k.gQ * qw * L ** 2 / 8
        i_ = pil.h / math.sqrt(12)
        lam = L / i_
        lrel = lam / math.pi * math.sqrt(GL30["fc0"] / GL30["E05"])
        kk = 0.5 * (1 + 0.1 * (lrel - 0.3) + lrel ** 2)
        kc = 1 / (kk + math.sqrt(kk ** 2 - lrel ** 2))
        ua = N_a / (kc * fd(GL30, "fc0") * pil.A) + M_a / (fd(GL30, "fm") * kh(GL30, 115) * pil.W)
        ub = N_b / (kc * fd(GL30, "fc0", dur="lyhyt") * pil.A) + M_b / (fd(GL30, "fm", dur="lyhyt") *
                                                                          kh(GL30, 115) * pil.W)
        ka = max(ua, ub)
        rivit.append((nimi, f"{L:.0f}", f"{lrel:.2f}", f"{kc:.2f}", f"{N_a / 1000:.1f}", f"{lev:.0f}",
                      f"{max(M_a, M_b) / 1e6:.2f}", f"{ka * 100:.0f} %", f"{Rup / 1000:.1f}"))
        pil_max[nimi] = dict(N=N_a, Nup=Rup, x=x, y=y, L=L)
        r.tarkistukset.append(dict(tunnus="C1", kohde=f"pilari {nimi}, puristus + taivutus", ed=ka, rd=1.0, yks="",
                                   ka=ka, huom=""))
    r.taulu(["pilari", "L mm", "λ_rel", "k_c", "N_Ed kN (a)", "tuulen lev. mm", "M_Ed kNm", "käyttöaste",
             "nosto N_Ed kN"], rivit)
    tulos["pilarit"] = pil_max
    kamax = max(t["ka"] for t in r.tarkistukset if t["tunnus"] == "C1")
    r(f"Suurin käyttöaste {kamax * 100:.0f} %. Nostovoima pilarin yläpäässä (0,9G – 1,5W), ilman "
      "jäykistyksen lisävoimia; ks. kohta 8.")
    r()

    # ------------------------------------------------ 7 lasiseinän karmit (VE2)
    if ve2:
        r("## 6b Lasiseinän karmitolpat 90x90 GL30c (VE2)")
        r()
        mod = (X_OUT - P / 2 - WALL_J - 3 * 90) / 3
        L = (beam_top(PU1) - palkki.h) - 28
        kar = Sec("90x90", 90, 90, GL30)
        qw = k.w_seina * (mod + 90) / 1000
        M = k.gQ * qw * L ** 2 / 8
        r(f"Kantamaton karmitolppa, jänne lattiasta välipalkin alapintaan L = {L:.0f}, kuormitusleveys "
          f"{mod + 90:.0f} mm.")
        r()
        r.tarkista("L1", "karmitolppa, taivutus tuulesta", M / kar.W, fd(GL30, "fm", dur="lyhyt") * kh(GL30, 90),
                   "MPa", f"M_Ed = {M / 1e6:.2f} kNm")
        w = 5 * qw * L ** 4 / (384 * kar.EI)
        r.tarkista("L2", "karmitolppa, taipuma tuulesta", w, L / 300, "mm", "raja L/300, lasivalmistajan raja "
                   "tarkistetaan")
        r()

    # ------------------------------------------------ päädyn liukuovien ylätuki
    r("## 6c Päädyn liukuovien ylätuki 48x98 C24")
    r()
    hdr = Sec("48x98", 98, 48, C24)                                   # vaakakuorma: 48 mm on taivutuskorkeus
    Lh = PY_END[1] - PY_END[0] - P
    h_ovi = (beam_top(PF) - 123 - 60) / 1000
    h_lasi = max(0.0, (ktop(PU2) - ROOF_BUILD - (beam_top(PF) - 123 + 98)) / 1000)
    q_k = k.w_seina * (h_ovi / 2 + h_lasi / 2)                        # kN/m = N/mm
    Mh = k.gQ * q_k * Lh ** 2 / 8
    h_kolmio = ktop(YC) - ROOF_BUILD - (beam_top(PF) - 123 + 98)      # mm, kolmion korkeus harjalla
    sig_tolppa = k.gQ * k.w_seina * 0.6 * h_kolmio ** 2 / 8 / (98 * 48 ** 2 / 6)   # MPa, tolppa k600 lappeellaan
    r(f"Päätypilarit on siirretty {GABLE_IN} mm sisemmäs lattian reunasta, jotta liukuovet ja niiden alakisko "
      "mahtuvat lattialle pilarien ulkopuolelle. Ylätuki on pilarien ulkopinnassa reunapalkkien tasolla (alapinta "
      f"{(beam_top(PF) - 123) / 1000:+.3f}) ja kantaa yläkiskon sekä tuulen ovien yläosasta ja kiinteästä lasista "
      f"(kuormitusleveys {h_ovi / 2 + h_lasi / 2:.2f} m), jänne pilarien välissä {Lh:.0f}. Ovilehtien paino "
      "alakiskolle (lattia). Ylätuki jatkuu myös etummaiseen (avoimeen) väliin ja toimii **umpilaudoitetun "
      "päätykolmion** alajuoksuna (muutettu 11.12.2026, ennen kiinteä lasi). Kolmion runko 48x98 C24 k600 "
      "lappeellaan pilarien ulkopinnan tasossa (tolppien jänne enintään "
      f"{h_kolmio:.0f} mm, tuulen taivutusjännitys {sig_tolppa:.1f} MPa), vaakasuorat naulausrimat 22x100 k600 (alin ylätuen "
      "kyljessä) ja peiterimalaudoitus; ei vaneria (tilaajan valinta 11.12.). Kolmion paino (n. 0,25 kN/m²) on ylätuelle ja pilareille merkityksetön.")
    r()
    r.tarkista("H1", "päädyn ylätuki, taivutus tuulesta", Mh / hdr.W,
               fd(C24, "fm", dur="lyhyt") * kh(C24, 48), "MPa", f"M_Ed = {Mh / 1e6:.2f} kNm")
    w_h = 5 * q_k * Lh ** 4 / (384 * hdr.EI)
    r.tarkista("H2", "päädyn ylätuki, taipuma tuulesta (yläkisko)", w_h, min(Lh / 500, 3.0), "mm",
               "raja min(L/500; 3 mm)")
    r()

    # ------------------------------------------------ 8 jäykistys
    r("## 7 Jäykistys")
    r()
    h_seina = beam_top(PF) - 123 - pb
    Ly = 4.0 + 0.5                                                  # keittiön pituus + päätyräystäs, m
    Hkatto = (beam_top(YC) + ROOF_BUILD - (beam_top(PF) - 123)) / 1000
    A_etu = Ly * (h_seina / 1000 / 2 + Hkatto)                      # yläpään osuus seinästä + katto
    F_y = 0.85 * (0.8 + 0.5) * k.qp * A_etu                         # kN, ominais
    leveys_paaty = (FACE_E - FACE_B) / 1000
    A_paaty = leveys_paaty * (h_seina / 1000 / 2) + 0.5 * leveys_paaty * Hkatto
    F_x = 0.85 * (0.8 + 0.5) * k.qp * A_paaty
    r("Tuulikuorma katon tasoon (seinien yläpään osuus + katon pystyprojektio), c_f ≈ 0,85·(0,8 + 0,5):")
    r()
    r(f"- Tuuli etusivulle (y-suunta): A = {A_etu:.1f} m² → F_y,k = {F_y:.1f} kN. Kattolevy (tuulisiteet) "
      "jakaa puolet hirsipäätyyn J (1. vasan välikappaleet ja kannakkeet) ja puolet päädyn vetotangoille.")
    r(f"- Tuuli päätyyn (x-suunta): A = {A_paaty:.1f} m² → F_x,k = {F_x:.1f} kN. Siirtyy palkkien kautta "
      "hirsipäätyyn J (kannakkeet veto/puristus) ja takaseinän levyjäykistykseen.")
    r()
    # tuulisiteet
    H_d = k.gQ * F_y / 2 * 1000                                     # N, päädyn osuus = kattolevyn tukireaktio
    pituus_x = (BR_X1 - BR_X0) / 2
    leveys_y = (YC - PF) / COS
    sin_t = leveys_y / math.hypot(pituus_x, leveys_y)
    F_side = H_d / 2 / sin_t                                        # kaksi lapetta
    A_net = 2 * (40 - 3 * 5)
    NRd_vanne = min(80 * 250 / GM0, 0.9 * A_net * 360 / GM2)
    r(f"Tuulisiteet 40x2 (S250GD, reikärivi 3 x ø5): kattolevyn tukireaktio päädyssä H_Ed = {H_d / 1000:.1f} kN, "
      f"jakautuu kahdelle lappeelle; sidekentän diagonaalin kulma sin θ = {sin_t:.2f}.")
    r()
    r.tarkista("J1", "tuulisiteen veto", F_side / 1000, NRd_vanne / 1000, "kN")
    Fn = 0.9 * 1150 / GM_LIITOS                                      # ankkurinaula 4,0x40, ks. kohta 8
    n_naula = math.ceil(F_side / Fn)
    r(f"  - Siteen pään kiinnitys: {n_naula} ankkurinaulaa 4,0x40 (F_v,Rd = {Fn / 1000:.2f} kN/naula), vähintään 4.")
    r()
    # vetotangot päädyssä
    nb = 2
    H_b = H_d / nb
    rod = []
    ROD_BAYS_ = ((0, 1), (3, 4))
    for i, j in ROD_BAYS_:
        b = PY_END[j] - PY_END[i] - P
        hh = min(beam_top(PY_END[i]), beam_top(PY_END[j])) - palkki.h - pb
        Fr = H_b * math.hypot(b, hh) / b
        Vp = H_b * hh / b
        rod.append((Fr, Vp, b, hh))
    Fr, Vp, b, hh = max(rod)
    FtRd = 0.9 * 400 * 84.3 / GM2
    r(f"Päädyn vetotangot ø12 (M12, lujuus 4.6, A_s = 84,3 mm²) kahdessa uloimmassa välissä: H = {H_b / 1000:.1f} kN "
      f"per väli, väli {b:.0f} x {hh:.0f} mm.")
    r()
    r.tarkista("J2", "vetotangon veto", Fr / 1000, FtRd / 1000, "kN")
    r(f"  - Vetotangon pystykomponentti pilarin alapäähän: nosto/puristus ±{Vp / 1000:.1f} kN (lisätään "
      "pilarin ankkurointiin ja perustukseen).")
    tulos["Vp_tanko"] = Vp
    tulos["F_tanko"] = Fr
    # päätykolmio: vaikutus päädyn jäykistykseen (kehävaikutus vs. vetotangot)
    h_p = (beam_top(PF) - 123 - pb)                                  # pilarin pituus ylätukeen, mm
    EI_p = GL30["E"] * P ** 4 / 12
    k_kehä = len(PY_END) * 3 * EI_p / h_p ** 3                       # N/mm, pilarit kiinnitetty kolmioon (yläraja)
    k_tanko = 0
    for i, j in ROD_BAYS_:
        b_ = PY_END[j] - PY_END[i] - P
        L_ = math.hypot(b_, h_p)
        k_tanko += 210000 * 84.3 / L_ * (b_ / L_) ** 2               # yksi vedetty tanko / väli
    tulos["k_kehä_osuus"] = k_kehä / k_tanko
    r(f"**Päätykolmion vaikutus jäykistykseen** (peiterimalaudoitus rimoilla, ei vaneria, muutettu 11.12.): kolmio on "
      f"ylätuen yläpuolella ({(beam_top(PF) - 123 + 98) / 1000:+.3f} → vasojen alapinta), eli pilarien yläpäiden "
      "ja kattotason välissä. Päädyn vaakavoima tulee kattotasosta pilarien yläpäihin ja siirtyy perustukselle "
      "pilarien välissä, ylätuen alapuolella – siellä ovat liukuovet, joten **vetotangot tarvitaan edelleen**. "
      "Vanerilla jäykistetty kolmio sitoisi pilarien ja palkkien päät levyksi, mutta senkin kehävaikutus olisi "
      f"vain n. {k_kehä:.0f} N/mm eli {k_kehä / k_tanko * 100:.0f} % vetotankojen jäykkyydestä "
      f"({k_tanko:.0f} N/mm). Siksi vaneri jätetään pois: pelkkä laudoitus rimoilla ei ole jäykistävä levy, "
      "eikä kolmiota lasketa jäykistykseen. Rungon tolpat ja ylätuki sitovat kuitenkin sisempien pilarien "
      "yläpäät sivusuunnassa ylätuen yläpuolelta, ja kolmio poistaa lasin liikevaraongelman päädyn yläosasta. "
      "x-suuntaiseen jäykistykseen (takaseinä, kannakkeet) kolmio ei vaikuta.")
    r()
    tulos["F_side"] = F_side
    tulos["n_naula_side"] = n_naula
    r()
    # takaseinä levyjäykistys
    Lw = (X_OUT - WALL_J - P / 2) / 1000
    F_w = k.gQ * F_x                                                  # koko x-kuorma takaseinälle (varmalla puolella)
    naula_seina = 0.9 * 0.70 / GM_LIITOS                              # kN, 2,8x50 kuumasinkitty, vaneri 12
    s_n = 100
    FvRd = naula_seina * Lw * 1000 / s_n
    r(f"Takaseinä (rankarunko 48x98 k600 + havuvaneri 12 mm), pituus {Lw:.2f} m, naulaus 2,8x50 k{s_n} "
      f"levyn reunoilla (F_f,Rd ≈ {naula_seina:.2f} kN/naula, EN 1995-1-1 9.2.4.2 menetelmä A):")
    r()
    r.tarkista("J3", "takaseinän levyjäykistys", F_w, FvRd, "kN", "koko x-suuntainen tuuli takaseinälle")
    T_hold = F_w * h_seina / 1000 / Lw
    r(f"  - Seinän päätytolpan ankkurointi (nosto): {T_hold:.1f} kN.")
    # kannakkeiden aksiaalivoima
    N_kann = k.gQ * F_x / 2 / 3
    tulos["T_hold"] = T_hold
    tulos["H_J"] = k.gQ * F_y / 2
    tulos["N_kannake"] = N_kann
    r(f"- Hirsipäädyn kannakkeet: x-suuntainen tuuli (puolet kattotasoon, jaettuna 3 kannakkeelle) N_Ed = "
      f"±{N_kann:.1f} kN / kannake; y-suuntainen tuuli 1. vasan välikappaleille ja kannakkeille yhteensä "
      f"{k.gQ * F_y / 2:.1f} kN.")
    r()

    # ------------------------------------------------ 9 liitokset
    r("## 8 Liitokset")
    r()
    # ---- apufunktiot (EN 1995-1-1 8.2 ja 8.5, köysivaikutus jätetty huomiotta)
    def fh_b(rho, d, a90=False):                                     # pultti/tappi, f_h,0,k tai f_h,90,k
        f = 0.082 * (1 - 0.01 * d) * rho
        return f / (1.35 + 0.015 * d) if a90 else f

    def My_b(d, fu=800):
        return 0.3 * fu * d ** 2.6

    def st_ohut(fh, t, d, My):                                       # teräs-puu, ohut levy, yksileikkeinen (8.9)
        return min(0.4 * fh * t * d, 1.15 * math.sqrt(2 * My * fh * d))

    def st_paksu(fh, t, d, My):                                      # teräs-puu, paksu levy / keskilevy (8.10, 8.11)
        return min(fh * t * d, fh * t * d * (math.sqrt(2 + 4 * My / (fh * d * t ** 2)) - 1),
                   2.3 * math.sqrt(My * fh * d))

    def st_2ohut(fh, t2, d, My):                                     # ohuet ulkolevyt, kaksileikkeinen (8.13), 2 leikettä
        return 2 * min(0.5 * fh * t2 * d, 1.15 * math.sqrt(2 * My * fh * d))

    kmS, kmW = KMOD[("SC2", "keski")], KMOD[("SC2", "lyhyt")]
    rhoGL = GL30["rho"]
    a3t = lambda d: max(7 * d, 80)                                   # noqa: E731, kuormitettu pää (pultti)
    lii = {}

    # K1 kannake hirsipäätyyn: 4 x M16 8.8 hirren läpi (2 kerrosta), 2 x M12 palkin läpi
    d = 16
    rhok = O("hirsi_rhok")
    t1 = O("t_hirsi")
    fh90 = fh_b(rhok, d, True)
    My = My_b(d)
    FvRk = st_paksu(fh90, t1, d, My)
    FvRd = kmS * FvRk / GM_LIITOS
    RJ = max(tulos["välipalkki"]["R_J"], tulos["harjapalkki"]["R_J"])
    RJ_up = max(tulos["välipalkki"]["R_J_up"], tulos["harjapalkki"]["R_J_up"])
    nb = 4
    e1, z1, z2 = 65, 250, 60                       # kuorman epäkeskisyys ja pulttirivit levyn alareunasta (detalji 5.1)
    T_b = RJ * e1 * z1 / (2 * (z1 ** 2 + z2 ** 2)) + N_kann * 1000 / nb      # N / ylempi pultti
    A_al = 60 * 60 - math.pi * 9 ** 2
    FaxRd = kmS * 3 * 2.2 * A_al / GM_LIITOS        # aluslevyn puristus hirteen (8.5.2), f_c,90,k 2,2 (C18)
    ka_K1 = (T_b / FaxRd) ** 2 + (RJ / nb / FvRd) ** 2
    r(f"**K1 Väli- ja harjapalkin teräskannake hirsipäätyyn J** (detalji 5.1–5.2). **4 x M16 8.8** hirren läpi "
      "kahteen hirsikerrokseen, taustalevy 200x310x10, aluslevyt 60x60x6 hirren sisäpinnassa. Leikkaus: paksu "
      f"teräslevy, kuorma kohtisuoraan syitä vastaan: f_h,90,k = {fh90:.1f} MPa (ρ_k = {rhok}, t = {t1} mm), "
      f"M_y,Rk = {My / 1000:.0f} Nm → F_v,Rd = {FvRd / 1000:.1f} kN/pultti. Hyllyn kuorma {e1} mm seinästä "
      f"aiheuttaa momentin, jonka ylempi pulttipari ottaa vetona (rivit {z1} ja {z2} mm levyn alareunasta, "
      f"puristus levyn alareunassa) + aksiaalivoima ±{N_kann:.1f} kN / {nb}: F_ax,Ed = {T_b / 1000:.2f} kN/pultti; "
      f"aluslevyn puristus hirteen F_ax,Rd = 3·f_c,90,d·A = {FaxRd / 1000:.1f} kN (f_c,90,k 2,2 MPa, oletus).")
    r()
    r.tarkista("K1", f"kannake, pultit hirteen: {nb} x M16, leikkaus {RJ / nb / 1000:.1f} kN + veto "
               f"{T_b / 1000:.2f} kN / pultti", ka_K1, 1.0, "", "(F_ax/R_ax)² + (F_v/R_v)²")
    # palkin M12 sivulevyjen läpi: nosto (kohtisuoraan syitä) ja aksiaalivoima (syiden suuntaan) yhdessä
    FvM12_90 = kmW * st_2ohut(fh_b(rhoGL, 12, True), PALKKI.b, 12, My_b(12)) / GM_LIITOS
    F_pb = math.hypot(RJ_up, N_kann * 1000)
    r.tarkista("K1b", "kannake, palkin 2 x M12 (sivulevyt 6, kaksileikkeinen)", F_pb / 1000, 2 * FvM12_90 / 1000, "kN",
               f"nosto {RJ_up / 1000:.1f} + aksiaali {N_kann:.1f} kN, f_h,90")
    r(f"  - M12-pultit palkissa: etäisyys palkin päästä ≥ {a3t(12)} mm (kuormitettu pää, aksiaalivoima seinää "
      "kohti) ja palkin alareunasta ≥ 4d = 48 mm → sivulevyt 130x150x6, pultit 90 mm palkin päästä, 50 ja 115 mm "
      "alapinnasta.")
    # hitsit: sivulevyt taustalevyyn a4 molemmin puolin, korkeus 150
    fvw = 470 / (math.sqrt(3) * 0.9 * GM2)
    Aw, Ww = 4 * 4 * 150, 4 * 4 * 150 ** 2 / 6
    s_w = math.hypot(RJ / Aw, RJ * (e1 - 10) / Ww)
    r.tarkista("K1c", "kannake, sivulevyjen hitsit taustalevyyn (a4, 4 x 150)", s_w, fvw, "MPa", "S355, f_vw,d")
    r("  - Pultit eri hirsikerroksiin, reunaetäisyys hirren yläpinnasta ≥ 4d = 64 mm, väli ≥ 4d. "
      "**Edellyttää, että kannakkeen kohdalla on hirttä** (ei kevytrakenteista päätykolmiota) – tarkistetaan.")
    tulos["K1_pultit"] = nb
    tulos["K1_FvRd"] = FvRd
    lii["K1"] = ka_K1
    r()

    # K2 kattotuoliankkurit
    Fnail = 0.9 * 1150 / GM_LIITOS
    n_k2 = 4
    r(f"**K2 Vasa – palkki, kattotuoliankkuri jokaisessa risteyksessä** (detalji 6.1–6.2). Ankkurinaula 4,0x40 "
      f"teräslevyn läpi (ohut levy): F_v,Rk ≈ 1,15 kN → F_v,Rd = {Fnail / 1000:.2f} kN (tuuli, kmod 0,9). Ankkurissa "
      f"{n_k2} naulaa vasaan ja {n_k2} palkkiin; mitoittaa toisen puolen naulat. Nostovoima (0,9G – 1,5W) "
      "suurimmalla kuormitusleveydellä:")
    r()
    r.taulu(["tuki", "nosto F_Ed kN", "kapasiteetti kN", "KA"],
            [(nm, f"{F:.2f}", f"{n_k2 * Fnail / 1000:.2f}", f"{F * 1000 / (n_k2 * Fnail) * 100:.0f} %")
             for nm, F in F_anc.items()])
    Fk2 = max(F_anc.values())
    r.tarkista("K2", f"kattotuoliankkuri, {n_k2} + {n_k2} ankkurinaulaa 4,0x40", Fk2, n_k2 * Fnail / 1000, "kN",
               "tuotteen ilmoittama nostokestävyys oltava ≥ F_Ed")
    lii["K2"] = Fk2 * 1000 / (n_k2 * Fnail)
    r()

    # K3 palkki – pilari (pilarihattu)
    rivit = []
    for nimi, p in pil_max.items():
        Nup = p["Nup"]
        if abs(p["y"] - PY_END[0]) < 1 or abs(p["y"] - PY_END[-1]) < 1 or abs(p["y"] - PU1) < 1 or \
                abs(p["y"] - PU2) < 1:
            if abs(p["x"] - X_OUT) < 1:
                Nup += tulos["Vp_tanko"]
        rivit.append((nimi, f"{p['N'] / 1000:.1f}", f"{p['Nup'] / 1000:.1f}", f"{Nup / 1000:.1f}"))
        p["Nup_tot"] = Nup
    r("**K3 Palkki – pilari ja K4 pilari – anturapalkki.** Mitoittavat voimat (vetotankojen pystykomponentti "
      "vaikuttaa vain pilarin alapäähän, koska tangon yläpää on kiinni pilarissa):")
    r()
    r.taulu(["pilari", "puristus N_Ed kN", "nosto yläpäässä kN (katto)", "nosto alapäässä kN (sis. vetotangot)"],
            rivit)
    N_max = max(p["N"] for p in pil_max.values())
    reuna = [p for n_, p in pil_max.items() if "reuna" in n_]
    GLp = [p for n_, p in pil_max.items() if "reuna" not in n_]
    up_GL = max(p["Nup"] for p in GLp)
    up_re = max(p["Nup"] for p in reuna)
    fc0d = kmS * GL30["fc0"] / GL30["gM"]
    fc90d = kmS * GL30["fc90"] / GL30["gM"]
    r("Pilarihattu (detalji 5.3): pohjalevy 130x130x8, sivulevyt 6 mm palkin ja pilarin sivuilla, 2 x M12 8.8 "
      "palkin ja 2 x M12 8.8 pilarin läpi; reunapalkin pilarilla (6.1) 1 x M10 reunapalkin ja 2 x M12 pilarin läpi.")
    r()
    r.tarkista("K3a", "pilarihattu, pilarin pään puristus (syiden suuntaan)", N_max / P ** 2, fc0d, "MPa")
    l_ef = 130 + 2 * 30
    r.tarkista("K3b", "pilarihattu, palkin tukipaine pohjalevyllä", N_max / (PALKKI.b * l_ef), 1.75 * fc90d, "MPa",
               f"l_ef = {l_ef}, k_c,90 = 1,75")
    Fp_M12 = kmW * st_2ohut(fh_b(rhoGL, 12), P, 12, My_b(12)) / GM_LIITOS          # pilari, syiden suuntaan
    Fb_M12 = kmW * st_2ohut(fh_b(rhoGL, 12, True), PALKKI.b, 12, My_b(12)) / GM_LIITOS
    r.tarkista("K3c", "pilarihattu, nosto: 2 x M12 palkin ja 2 x M12 pilarin läpi", up_GL / 1000,
               2 * min(Fp_M12, Fb_M12) / 1000, "kN", f"pilarin pultit ≥ {a3t(12)} mm pilarin yläpäästä")
    Fe_M10 = kmW * st_2ohut(fh_b(C24["rho"], 10, True), 48, 10, My_b(10)) / GM_LIITOS
    r.tarkista("K3d", "reunapalkin pilarihattu, nosto: 1 x M10 reunapalkin läpi", up_re / 1000, Fe_M10 / 1000, "kN")
    lii["K3"] = max(up_GL / (2 * min(Fp_M12, Fb_M12)), up_re / Fe_M10, N_max / (PALKKI.b * l_ef) / (1.75 * fc90d))
    r()

    # K4 pilarikenkä anturapalkkiin: 2 x M12 kemiallinen ankkuri, h_ef 110, palkin suuntaisesti s = 110
    up4 = max(p["Nup_tot"] for p in pil_max.values())
    V4 = 2000.0
    hef, d4, s4, c1, c2 = 110, 12, 110, 57, 55     # takalinjan kulmapilari: c1 varren ulkopintaan, c2 varren päähän
    fck = 25
    NRk0 = 7.7 * math.sqrt(fck) * hef ** 1.5
    ccr = 1.5 * hef
    AcN = (min(c2, ccr) + s4 + ccr) * (c1 + min(O("b_varsi") - c1, ccr))
    psi_s = 0.7 + 0.3 * min(c1, c2) / ccr
    NRd_c = NRk0 * AcN / (3 * hef) ** 2 * psi_s / 1.5
    tau_cr, tau_ucr = 7.0, 12.0                    # MPa, sidoslujuus (OLETUS, tyypillinen epoksi M12 C25/30)
    scr_p = min(7.3 * d4 * math.sqrt(tau_ucr), 3 * hef)
    ccr_p = scr_p / 2
    ApN = (min(c2, ccr_p) + s4 + ccr_p) * (c1 + min(O("b_varsi") - c1, ccr_p))
    psi_sp = 0.7 + 0.3 * min(c1, c2) / ccr_p
    NRd_p = math.pi * d4 * hef * tau_cr * ApN / scr_p ** 2 * psi_sp / 1.5
    lf = min(hef, 12 * d4)
    al, be = 0.1 * (lf / c1) ** 0.5, 0.1 * (d4 / c1) ** 0.2
    VRk0 = 1.7 * d4 ** al * lf ** be * math.sqrt(fck) * c1 ** 1.5
    AcV = (min(c2, 1.5 * c1) + s4 + 1.5 * c1) * 1.5 * c1
    psi_sV = 0.7 + 0.3 * min(c2, 1.5 * c1) / (1.5 * c1)
    VRd_c = VRk0 * AcV / (4.5 * c1 ** 2) * psi_sV / 1.5
    r(f"**K4 Pilarikenkä anturapalkkiin** (detalji 6.3–6.4): pohjalevy 160x100x10, **2 x M12 kemiallinen ankkuri** "
      f"h_ef ≥ {hef}, väli {s4} palkin suuntaisesti. Mitoittaa takalinjan kulmapilari: nosto {up4 / 1000:.1f} kN "
      f"(sis. vetotangot), vaakavoima ≤ {V4 / 1000:.0f} kN, reunaetäisyydet c₁ = {c1} (varren ulkopinta) ja "
      f"c₂ = {c2} (varren pää). Yksinkertaistettu EN 1992-4, halkeillut betoni C25/30, γ_M = 1,5; sidoslujuus "
      f"τ_Rk,cr = {tau_cr} MPa on **oletus** – tarkistetaan valitun ankkurin arvoilla tai valmistajan ohjelmalla "
      "(reunaetäisyys on pieni; vaihtoehto valuun asennettavat kierretangot). Halkeaminen: varressa raudoitus.")
    r()
    r.tarkista("K4a", "pilarikenkä, ankkurit: betonin kartiomurto (veto)", up4 / 1000, NRd_c / 1000, "kN",
               f"A_c,N/A⁰ = {AcN / (3 * hef) ** 2:.2f}, ψ_s = {psi_s:.2f}")
    r.tarkista("K4b", "pilarikenkä, ankkurit: sidosmurto (veto)", up4 / 1000, NRd_p / 1000, "kN")
    r.tarkista("K4c", "pilarikenkä, ankkurit: reunamurto (leikkaus kohti reunaa c₁)", V4 / 1000, VRd_c / 1000, "kN")
    bN, bV = max(up4 / NRd_c, up4 / NRd_p), V4 / VRd_c
    r.tarkista("K4d", "pilarikenkä, ankkurit: veto + leikkaus", bN ** 1.5 + bV ** 1.5, 1.0, "", "β_N^1,5 + β_V^1,5")
    Fk4 = kmW * 2 * st_paksu(fh_b(rhoGL, 12), (P - 8) / 2, 12, My_b(12)) / GM_LIITOS   # keskilevy 8, 2 leikettä
    r.tarkista("K4e", "pilarikenkä, pilarin 2 x M12 keskilevyn läpi (nosto)", up4 / 1000, 2 * Fk4 / 1000, "kN",
               f"pultit ≥ {a3t(12)} mm pilarin alapäästä, väli ≥ 5d = 60")
    lii["K4"] = max(up4 / NRd_c, up4 / NRd_p, bN ** 1.5 + bV ** 1.5, up4 / (2 * Fk4))
    r()

    # vetotangon pää: levy 80x160x8 + korvake, 2 x M12 8.8 läpipultti pilarin läpi
    Ft = tulos["F_tanko"]
    Fr_M12 = kmW * st_ohut(fh_b(rhoGL, 12, True), P, 12, My_b(12)) / GM_LIITOS
    r.tarkista("T1", "vetotangon pää, levy pilariin 2 x M12 8.8 läpipultti", Ft / 1000, 2 * Fr_M12 / 1000, "kN",
               "yksileikkeinen, ohut levy, f_h,90 (varmalla puolella)")
    r(f"  - Alapään levyssä alempi pultti ≥ {a3t(12)} mm pilarin alapäästä (kuormitettu pää). Aiempi 2 x ruuvi "
      "10x100 ei riittänyt (n. 140 %).")
    lii["T1"] = Ft / (2 * Fr_M12)
    r()

    # päädyn ylätuki pilariin: 2 x ruuvi 8x160 / pilari, tuulen imu → ulosveto
    R_h = k.gQ * q_k * Lh                                             # N, kahden puolikkaan jänteen reaktio
    l_ef8 = 160 - 48
    fax = 0.52 * 8 ** -0.5 * l_ef8 ** -0.1 * rhoGL ** 0.8
    Fax8 = min(fax * 8 * l_ef8 * (rhoGL / 350) ** 0.8, 10.5 * 20 ** 2 * (C24["rho"] / 350) ** 0.8)
    Fax8_d = kmW * Fax8 / GM_LIITOS
    r.tarkista("H3", "päädyn ylätuki, kiinnitys pilariin 2 x ruuvi 8x160 (tuulen imu)", R_h / 1000,
               2 * Fax8_d / 1000, "kN", "ulosveto / kannan läpivetäytyminen (kanta 20)")
    lii["H3"] = R_h / (2 * Fax8_d)
    r()

    # 1. vasan välikappaleet hirsiin: kulmalevy 6 mm, 2 x ruuvi 8x120 / välikappale
    H_blk = k.gQ * F_y / 2 / 2 * 1000                                # N / välikappale (kaikki y-voima välikappaleille)
    dE = 6.0
    Fs8 = kmW * st_ohut(fh_b(rhok, dE), 114, dE, My_b(dE, 600)) / GM_LIITOS
    r.tarkista("J4", "1. vasan välikappale hirteen, kulmalevy 2 x ruuvi 8x120", H_blk / 1000, 2 * Fs8 / 1000, "kN",
               "koko y-voima välikappaleille (varmalla puolella), d_ef = 6")
    lii["J4"] = H_blk / (2 * Fs8)
    tulos["liitokset"] = lii
    r()
    r("**K5 Lattian pituuspalkit laatan reunaan**: ks. kohta 9 (tukireaktio lasketaan lattian yhteydessä).")
    r()

    # ------------------------------------------------ 10 lattia
    r("## 9 Lattia")
    r()
    LY = long_y(ve2)
    kansi = Sec("kansilauta 28x120", 120, 28, C24, sc="SC3")
    fmk = fd(C24, "fm", "SC3") * kh(C24, 28)
    def kansi_M(cc):
        tk = [i * cc for i in range(5)]
        best = 0
        for a in np.linspace(0.3, 0.5, 5):
            rr = ratkaise(0, tk[-1], tk, kansi.EI, P=[(round(a * cc, 3), k.gQ * O("Q_lattia") * 1000)],
                          q=[(0, tk[-1], k.gG * kansi.g)])
            best = max(best, rr["M"].max())
        return best
    r(f"Kansilauta jatkuvana poikkipalkkien yli, pistekuorma Q_k = {O('Q_lattia')} kN (50x50) yhdelle laudalle "
      "(SC3, keskipitkä, k_sys = 1). Hyötykuorman tasainen osa ei mitoita.")
    r()
    Mk = kansi_M(CROSS_CC)
    r.tarkista("L3", f"kansilauta 28x120, poikkipalkit k{CROSS_CC} (valittu, poikkeama – ks. selostus)", Mk / kansi.W, fmk, "MPa",
               f"M_Ed = {Mk / 1e6:.3f} kNm")
    r()
    rivit = []
    for b_, t_, cc in ((120, 28, 500), (120, 28, 400), (120, 28, 350), (145, 28, 400), (145, 28, 500),
                       (120, 34, 500)):
        kansi = Sec("", b_, t_, C24, sc="SC3")
        ka = kansi_M(cc) / kansi.W / (fd(C24, "fm", "SC3") * kh(C24, t_))
        rivit.append((f"{t_}x{b_}", f"k{cc}", f"{ka * 100:.0f} %", "OK" if ka <= 1 else "ei riitä",
                      "lattia +6 mm" if t_ != 28 else ""))
    r("Vaihtoehdot:")
    r()
    r.taulu(["kansilauta", "poikkipalkit", "käyttöaste", "tila", "huom."], rivit)
    tulos["kansivaihtoehdot"] = rivit
    # poikkipalkit
    vali = max(b - a for a, b in zip(LY, LY[1:]))
    L = vali - 48
    poikki = Sec("48x123", 48, 123, C24, sc="SC3")
    q = k.gQ * O("q_lattia") * CROSS_CC / 1000 + k.gG * O("g_lattia") * CROSS_CC / 1000
    M_q = q * L ** 2 / 8
    M_Q = k.gQ * O("Q_lattia") * 1000 * L / 4 + k.gG * O("g_lattia") * CROSS_CC / 1000 * L ** 2 / 8
    Md = max(M_q, M_Q)
    r(f"Poikkipalkit 48x123 kyll. k{CROSS_CC}, jänne {L:.0f} (pituuspalkkien suurin väli {vali:.0f}):")
    r()
    r.tarkista("L5", "poikkipalkki, taivutus", Md / poikki.W, fd(C24, "fm", "SC3") * kh(C24, 123), "MPa",
               f"M_Ed = {Md / 1e6:.2f} kNm (q tai Q)")
    w = 5 * (O("q_lattia") + O("g_lattia")) * CROSS_CC / 1000 * L ** 4 / (384 * poikki.EI)
    r.tarkista("L6", "poikkipalkki, taipuma (ominais, välitön)", w, L / 400, "mm", "raja L/400")
    r()
    # pituuspalkit
    pit = Sec("48x123", 48, 123, C24, sc="SC3")                   # 12.12.: yksinkertainen (ennen 2x48x123)
    tribs = []
    for i, y in enumerate(LY):
        lo = FY0 if i == 0 else (LY[i - 1] + y) / 2
        hi = FY1 if i == len(LY) - 1 else (y + LY[i + 1]) / 2
        tribs.append(hi - lo)
    tw = max(tribs[1:])
    r(f"Pituuspalkit 48x123 kyll. (yksinkertainen, muutettu 12.12.2026 – ennen 2x48x123), suurin kuormitusleveys {tw:.0f} mm. Tukilinjat: terassin kohdalla laatan pääty "
      f"x {SLAB_X1} + anturat x {', '.join(f'{v:.0f}' for v in PX[1:])}; sen takana seinälinja J x {WALL_J} + "
      f"anturat x {X_IN:.0f}, {', '.join(f'{v:.0f}' for v in PX[1:])}.")
    r()
    Rmax_lattia, Rmax_laatta, Mmax, wmax, R_etu = 0, 0, 0, 0, 0
    Vmax_p = 0
    tukilinjat = [[SLAB_X1] + PX[1:], [WALL_J, X_IN] + PX[1:]]
    if ve2:                                                         # etureuna: vain pilarianturat
        tukilinjat.append([SLAB_X1] + PXF2)
    for li, tuet_l in enumerate(tukilinjat):
        x0l, x1l = tuet_l[0], KX1

        def lk(m, tw=tw, x0l=x0l, x1l=x1l, tuet_l=tuet_l):
            q = [(x0l, x1l, k.gG * O("g_lattia") * tw / 1000)]
            for a, b in segmentit(x0l, x1l, tuet_l):
                if m((a + b) / 2):
                    q.append((a, b, k.gQ * O("q_lattia") * tw / 1000))
            return [], q
        e = verho(x0l, x1l, tuet_l, pit.EI, lk)
        Mmax = max(Mmax, e["Mmax"].max(), -e["Mmin"].min())
        Vmax_p = max(Vmax_p, e["V"].max())
        Rv = max(v for s, v in e["Rmax"].items() if s != x0l)
        if li < 2:
            Rmax_lattia = max(Rmax_lattia, Rv)
        else:
            R_etu = Rv                                          # VE2 etureuna: reaktio pilarianturalle
        Rmax_laatta = max(Rmax_laatta, e["Rmax"][x0l])
        sk_ = ratkaise(x0l, x1l, tuet_l, pit.EI, q=[(x0l, x1l, (O("g_lattia") + O("q_lattia")) * tw / 1000)])
        wmax = max(wmax, max(wmax_valilla(sk_, a, b) for a, b in zip(tuet_l, tuet_l[1:])))
    r.tarkista("L7", "pituuspalkki, taivutus", Mmax / pit.W, fd(C24, "fm", "SC3") * kh(C24, 123), "MPa",
               f"M_Ed = {Mmax / 1e6:.2f} kNm")
    fvd = fd(C24, "fv", "SC3")
    r.tarkista("L9", "pituuspalkki, leikkaus", 1.5 * Vmax_p / (0.67 * pit.b * pit.h), fvd, "MPa",
               f"V_Ed = {Vmax_p / 1000:.1f} kN, k_cr = 0,67")
    l_tuki = 100                                                    # säädettävän jalan U-kengän pohja 48 x 100
    sig_t = max(Rmax_lattia, R_etu) / (pit.b * (l_tuki + 2 * 30))
    r.tarkista("L10", "pituuspalkki, tukipaine teräsjalan U-kengällä (48 x 100)", sig_t,
               1.5 * fd(C24, "fc90", "SC3"), "MPa", "l_ef = 100 + 2 x 30, k_c,90 = 1,5")
    Lmax = max(b_ - a_ for tl in tukilinjat for a_, b_ in zip(tl, tl[1:]))
    r.tarkista("L8", "pituuspalkki, taipuma (ominais, välitön)", wmax, Lmax / 400, "mm",
               f"raja L/400, L = {Lmax:.0f}")
    r(f"- Pituuspalkin tukireaktio: välianturat {Rmax_lattia / 1000:.1f} kN, laatan reunaan (K5) "
      f"{Rmax_laatta / 1000:.1f} kN" + (f", VE2 etureunan pilarianturat {R_etu / 1000:.1f} kN." if ve2 else "."))
    tulos["R_lattia"] = Rmax_lattia
    tulos["R_laatta"] = Rmax_laatta
    # K5 pituuspalkki laatan reunaan: L100x100x8, pituus 120, 2 x betoniruuvi ø10 h_ef 60, 4 x ruuvi 6x60 palkkiin
    e5, z5 = 56, 60                                # kuorman etäisyys laatan pinnasta, ruuvien vipuvarsi
    N5 = Rmax_laatta * e5 / z5 / 2
    V5 = Rmax_laatta / 2
    NRd5, VRd5 = 3000.0, 4000.0                    # N, betoniruuvi ø10 h_ef 60, C20/25 halkeillut (OLETUS, tuote)
    r(f"- **K5 pituuspalkki laatan reunaan** (detalji 7.1): kulmateräs L100x100x8, pituus 120, 2 x betoniruuvi ø10 "
      f"h_ef ≥ 60 laatan reunaan, 4 x ruuvi 6x60 palkkiin (sijainti; kuorma hyllyn tukipaineella). R_Ed = "
      f"{Rmax_laatta / 1000:.2f} kN, epäkeskisyys {e5} mm → veto {N5 / 1000:.2f} kN ja leikkaus {V5 / 1000:.2f} kN / "
      f"ruuvi. Betoniruuvin mitoitusarvot N_Rd {NRd5 / 1000:.1f} kN / V_Rd {VRd5 / 1000:.1f} kN ovat **oletus** "
      "(tyypillinen tuote, halkeillut C20/25) – tarkistetaan valitun tuotteen arvoilla ja laatan reunan kunto; "
      "ruuvin etäisyys laatan alapintaan ≥ 90 mm.")
    r.tarkista("K5", "pituuspalkin kulmateräs laattaan, betoniruuvi veto + leikkaus", N5 / NRd5 + V5 / VRd5, 1.0, "",
               "lineaarinen yhteisvaikutus")
    M5 = Rmax_laatta * (e5 - 8)
    r.tarkista("K5b", "kulmateräs L100x100x8, hyllyn taivutus", M5 / (120 * 8 ** 2 / 6), 235 / GM0, "MPa")
    tulos["liitokset"]["K5"] = max(N5 / NRd5 + V5 / VRd5, M5 / (120 * 8 ** 2 / 6) / 235)
    tulos["R_lattia_etu"] = R_etu
    r()

    # ------------------------------------------------ 11 perustukset
    r("## 10 Perustukset")
    r()
    zm, tm, tx_ = O("z_murske"), O("t_murske"), O("t_xps")
    sX = O("sigma_Rd_xps")
    bj, hj = O("b_jalka") / 1000, O("h_jalka") / 1000                # anturapalkin jalka (eristeen päällä)
    bv, hv = O("b_varsi") / 1000, O("h_varsi") / 1000                # näkyvä varsi
    b = bj
    w = (bj * hj + bv * hv) * 24                                     # kN/m
    r(f"Kesäkeittiön pohja on valmis routaeristetty sorapatja: sora, XPS {tx_} mm (Finnfoam), murske 0/32 {tm} mm, "
      f"murskepinta ≈ {zm / 1000:+.3f}. Syviä anturoita ei tehdä eikä eristettä rikota. Pilarit tukeutuvat "
      "yhtenäiseen teräsbetoniseen **T-anturapalkkiin** (U-muoto: etu-, pääty- ja takalinja): "
      f"**jalka {bj * 1000:.0f} x {hj * 1000:.0f}** suoraan eristeen päällä (murske poistetaan jalan kohdalta, "
      f"muovikalvo väliin) ja jalan päällä **varsi {bv * 1000:.0f} x {hv * 1000:.0f}** (yläpinta −0,130). "
      "Jalka on keskeisesti pilarilinjan alla ja peittyy 50 mm murskeella; näkyvä varsi on lattian reunan "
      "sisäpuolella (takalinjalla takaseinän ulkopinnan tasossa), joten perustus ei tule lattian reunan yli. "
      "Palkki jakaa kuorman eristeelle ja sen paino vastustaa tuulen nostoa; päädyn vetotankojen pystyvoimat "
      "kumoutuvat päätypalkissa. Etu- ja takalinjan pituuspalkit lepäävät varren päällä, muut pituuspalkit "
      "säädettävillä teräsjaloilla upotettujen harkkojen päällä. Yksittäiset matalat anturat eivät painollaan "
      f"riittäisi nostoon (enintään {max(p['Nup_tot'] for p in pil_max.values()) / 1000:.1f} kN / pilari).")
    r()
    PXF_ = PX if not ve2 else PXF2
    linjat = {   # nimi: (pituus mm, pilarit, pituuspalkki päällä koko matkan)
        "etulinja": ((X_OUT + b * 500) - (SLAB_X1 + 10), [(x, PF) for x in PXF_[:-1]], True),
        "takalinja": ((X_OUT + b * 500) - (WALL_J + 10), [(x, PR) for x in PX[:-1]], True),
        "päätylinja": ((PR - PF) + b * 1000, [(X_OUT, y) for y in PY_END], False),
    }
    tulos["anturapalkki"] = dict(bj=bj * 1000, hj=hj * 1000, bv=bv * 1000, hv=hv * 1000,
                                 linjat={k_: v[0] for k_, v in linjat.items()})
    pmap = {(round(p["x"]), round(p["y"])): p for p in pil_max.values()}
    q_lat = (k.gG * O("g_lattia") + k.gQ * O("q_lattia")) * tw / 1000      # kN/m pituuspalkilta
    rivit = []
    W_tot, up_tot = 0, 0
    for nimi, (L, pts, lattia) in linjat.items():
        L = L / 1000
        ps = [pmap[(round(x), round(y))] for x, y in pts]
        N = sum(p["N"] for p in ps) / 1000 + (q_lat * L if lattia else 3 * Rmax_lattia / 1000)
        Nd = N + k.gG * w * L
        up = sum(p["Nup"] for p in ps) / 1000
        W_tot += w * L
        up_tot += up
        rivit.append((nimi, f"{L:.2f}", len(ps), f"{Nd:.1f}", f"{Nd / (b * L):.0f}", f"{up:.1f}",
                      f"{0.9 * w * L:.1f}"))
    r(f"Palkin paino {w:.2f} kN/m. Linjat (kulmapilarit päätylinjassa, pituudet jalan mukaan):")
    r()
    r.taulu(["linja", "pituus m", "pilareita", "N_Ed kN (sis. palkki, lattia)", "keskim. pohjapaine kPa",
             "nosto kN (katto)", "0,9 × paino kN"], rivit)
    Lp = 1.0
    pmax = max(pil_max.values(), key=lambda p: p["N"])
    Nloc = (pmax["N"] + Rmax_lattia) / 1000 + k.gG * w * Lp
    r.tarkista("F1", f"anturapalkki, paikallinen pohjapaine eristeelle (L = {Lp} m pilarin alla)", Nloc / (b * Lp),
               sX, "kPa", f"XPS σ_Rd = {sX} kPa (oletus)")
    r.tarkista("F2", "anturapalkki, nosto koko U-palkille (0,9 × paino)", up_tot, 0.9 * W_tot, "kN",
               "katon nosto; vetotankojen voimat kumoutuvat palkissa")
    Lup = 2.0
    upmax = max(p["Nup"] for p in pil_max.values()) / 1000
    r.tarkista("F3", f"anturapalkki, paikallinen nosto (paino {Lup} m matkalta)", upmax, 0.9 * w * Lup, "kN")
    Vp = tulos["Vp_tanko"] / 1000
    s_ = PY_END[1] - PY_END[0]
    M_ed = max(Vp * s_ / 1000 / 2, upmax * Lup / 4, Nloc * Lp / 4)
    d = (hj + hv) * 1000 - 50
    M_rd = 0.9 * d * 2 * 113 * 500 / 1.15 / 1e6
    r.tarkista("F4", "anturapalkki, pituussuuntainen taivutus (2 T12 varren yläosassa ja jalassa)", M_ed, M_rd,
               "kNm", f"vetotankojen voimapari ±{Vp:.1f} kN välillä {s_:.0f}")
    # jalan poikittainen taivutus ulokkeena varren pinnasta (takalinja: varsi reunassa → pisin uloke)
    ul = max(bj - bv - 0.0525, (bj - bv) / 2)                         # m; varren keskilinja 52,5 mm pilarista
    p_e = Nloc / (b * Lp)                                              # kPa
    M_j = p_e * ul ** 2 / 2                                            # kNm/m
    M_jrd = 0.9 * (hj * 1000 - 40) * (1000 / 200 * 79) * 500 / 1.15 / 1e6   # T10 k200 jalan alapinnassa
    r.tarkista("F6", f"anturapalkin jalka, poikittainen taivutus (uloke {ul * 1000:.0f} mm, T10 k200)", M_j, M_jrd,
               "kNm/m", "takalinja, varsi ulkoreunassa")
    r("  - Raudoitus: varren yläosassa 2 T12, jalan alapinnassa 2 T12 pituussuuntaan ja T10 k200 poikittain, "
      "hakaset T8 k300 varresta jalkaan; kulmissa ja jatkoksissa limitys 600; betoni C25/30, peite 35. "
      "Pilarikengät kemiallisin ankkurein M12 (takalinjalla ankkurit palkin suuntaisesti, reunaetäisyys "
      "≥ 55 mm, tai valuun asennettavat kierretangot). Etulinjan pää 10 mm irti terassilaatan päädystä; 1. "
      f"etupilari {FRONT_IN} mm sisempänä, jotta ankkureille jää reunaetäisyyttä palkin päähän.")
    r()
    B = O("B_harkko") / 1000
    Wb = B * B * 0.1 * 24
    Nd = Rmax_lattia / 1000 + k.gG * Wb
    r(f"**Lattian anturaharkot {B * 1000:.0f} x {B * 1000:.0f} x 100** upotettuina suoraan eristeen päälle "
      "(murske poistetaan harkon kohdalta, 50 mm murskeen alla, eivät näy), päällä säädettävä teräsjalka "
      "pituuspalkkiin:")
    r()
    r.tarkista("F5", "lattian harkko, puristus eristeelle", Nd / B ** 2, sX, "kPa", f"N_Ed = {Nd:.1f} kN")
    tulos["harkko"] = dict(B=B * 1000, Nd=Nd, ka=Nd / B ** 2 / sX)
    r()
    r("Sorapatja ja routaeriste ulottuvat tilaajan tiedon mukaan riittävän kauas rakennuksesta (26.11.2026), "
      "joten kaikki anturapalkit ja harkot, myös saunan edustan etulattian harkot, ovat routasuojatulla alueella.")
    r()

    # ------------------------------------------------ yhteenveto
    r("## 11 Yhteenveto")
    r()
    r.taulu(["tunnus", "kohde", "käyttöaste", "tila"],
            [(t["tunnus"], t["kohde"], f"{t['ka'] * 100:.0f} %",
              "OK" if t["ka"] <= 1 else ("poikkeama" if t["tunnus"] == "L3" else "**EI RIITÄ**"))
             for t in r.tarkistukset])
    return r, tulos


# ================================================================ rakenneselostus
def selostus(tulokset, herkkyys):
    s = Raportti()
    s("# Rakenneselostus – kesäkeittiö saunan päätyyn")
    s()
    s(f"Päivitetty {PVM}. Valittu vaihtoehto **VE2A** (lasiseinä välipalkin linjassa, edessä avoin katos, "
      "terassi katkaistu). Laskelma: `statiikkalaskelma.md` (skripti `skriptit/statiikka.py`). Piirustukset: "
      "`kesakeittio_VE2/kesakeittio_VE2A_*` (arkki 4 = perustussuunnitelma). "
      "Laskelmat ja detaljit tarkastettu 12.12.2026 (suunnittelija); tarvittaessa tarkennetaan myöhemmin. "
      "Rakennuslupaa ei tarvita (tilaaja).")
    s()
    s("## 1 Kohde ja rakennejärjestelmä")
    s()
    s("Avoin/lasitettu puurunkoinen kesäkeittiö (4,0 x 5,6 m) olemassa olevan hirsisaunan (v. 1990) päädyn J "
      "jatkeena, lämmittämätön. Harjakatto 22,5° nykyisen harjan linjassa, valokate.")
    s()
    s("- **Pystykuormat**: valokate → ruoteet → vasat 48x98 k900 → väli- ja harjapalkit liimapuu GL30c 90x225 (jänne 3,79 m, "
      "tuet hirsipääty J teräskannakkein ja päätypilari) sekä reunapalkit 48x123 (pilareilla) → pilarit GL30c "
      "115x115 → pilarikengät → teräsbetoninen anturapalkki routaeristetyn sorapatjan päällä.")
    s("- **Jäykistys**: kattotason X-tuulisiteet 40x2 molemmissa lappeissa (levyrakenne) tukeutuvat hirsipäätyyn J "
      "(kannakkeet, 1. vasan välikappaleet, nurkkalevy) ja päädyssä vetotankoihin ø12 kahdessa uloimmassa "
      "pilarivälissä. Pituussuunnassa lisäksi takaseinän vanerijäykistys. Pilarit nivelellisiä.")
    s("- **Lattia**: kansilauta 28x120 → poikkipalkit 48x123 k500 → pituuspalkit 48x123 → laatan reuna ja "
      "pilarianturat; runko kyllästetty, tuulettuva.")
    s()
    s("## 2 Suunnitteluperusteet")
    s()
    s("- Eurokoodit SFS-EN 1990, 1991-1-1, 1991-1-3, 1991-1-4, 1995-1-1, 1993-1-1/1-8, 1997-1 ja Suomen "
      "kansalliset liitteet. Seuraamusluokka CC1, suunnittelukäyttöikä 50 v.")
    s("- Käyttöluokat: katto- ja runkorakenteet SC2 (katettu, ulkoilma), lattiarunko ja kansi SC3. "
      "Lattiarunko ja kansi painekyllästettyä (runko maan läheisyydessä luokka A).")
    s("- Materiaalit: sahatavara C24 (lujuuslajiteltu, CE), liimapuu GL30c, teräsosat kuumasinkittyjä, "
      "pultit 8.8 HDG, betoni C25/30 XC2/XF1.")
    s()
    s("## 3 Lähtötiedot ja oletukset")
    s()
    s("Oletukset (OLETUS) ovat varovaisia arvoja, joilla laskelma on tehty; ne tarkennetaan "
      "tuotevalinnan yhteydessä ja skripti ajetaan uudelleen.")
    s()
    s.taulu(["suure", "arvo", "peruste / tila"],
            [(v[2], f"{v[0]} {v[1]}".strip(), v[3]) for v in OLETUKSET.values()])
    s(f"**Lumikuorman herkkyys**: suurin käyttöaste katon palkeista, vasoista ja pilareista, kun väli- ja "
      f"harjapalkit ovat {PALKKI.nimi} ja muut oletukset pysyvät:")
    s()
    rivit = []
    for sk, ka in herkkyys:
        rivit.append((f"{sk:.2f}", f"{ka * 100:.0f} %"))
    s.taulu(["s_k kN/m²", "suurin käyttöaste"], rivit)
    s("## 4 Mitoituksen tulokset")
    s()
    rap, r1 = tulokset
    rivit = []
    for t in rap.tarkistukset:
        rivit.append((t["kohde"], f"{t['ka'] * 100:.0f} %",
                      ("poikkeama, ks. 5" if "kansilauta" in t["kohde"] else "**EI RIITÄ**") if t["ka"] > 1 else "OK"))
    s.taulu(["kohde", "käyttöaste", "tila"], rivit)
    s("## 5 Havainnot ja muutokset luonnokseen")
    s()
    pv = r1["palkkivaihtoehdot"]
    s("- **Väli- ja harjapalkit muutettu: 2x48x198 C24 → liimapuu GL30c 90x225** (24.11.2026). Alkuperäinen "
      "pari ei riittänyt oletetulla lumikuormalla (taivutus ja taipuma; vasat ovat jatkuvia, joten välipalkki "
      "saa n. 1,25-kertaisen kuorman). Vertailu:")
    s()
    s.taulu(["palkki", "taivutus KA", "taipuma KA", "välipalkin liike mm", "alapinta alempana mm", "tila"], pv)
    s("  Yläpinnan korko pysyy, alapinta laskee 27 mm: välipalkin alapinta +2.342, liukuoven aukko n. 2240. "
      "Palkki 90 leveä pilarin 115 päällä – pilarihattu/sivulevyt mitoitetaan 90-leveälle palkille.")
    s(f"- **Päätykolmio umpilaudoitettu** (11.12.2026, ennen kiinteä lasi): runko 48x98 k600 ylätuen päällä, "
      "naulausrimat ja peiterimalaudoitus, ei vaneria; ylätuki jatkettu myös etummaiseen väliin. Päädyn "
      "vaakavoimat kulkevat perustukselle ylätuen alapuolella, joten vetotangot säilyvät; vanerillakin kolmion "
      f"kehävaikutus olisi vain n. {r1['k_kehä_osuus'] * 100:.0f} % tankojen jäykkyydestä, joten vaneri jätettiin "
      "pois (tilaajan valinta 11.12.) eikä kolmiota lasketa jäykistykseen.")
    kv = r1["kansivaihtoehdot"]
    s(f"- **Kansilauta 28x120, poikkipalkit k{CROSS_CC} – tilaajan valinta 24.11.2026, poikkeama.** Pistekuorma "
      "Q_k = 2,0 kN yhdelle laudalle ei täyty (yksi lauta, "
      "SC3). Vaihtoehdot: " + "; ".join(f"{a} {b} {c}" + (f" ({e})" if e else "") for a, b, c, d, e in kv
                                        if d == "OK") + ". Jako k500 vastaa terasseilla yleistä käytäntöä (k500–600), ja tasaisen hyötykuorman "
      "osalta lattia riittää; paikallinen pistekuorma voi taivuttaa yksittäistä lautaa. Poikkeama on "
      "hyväksytty (suunnittelija 12.12.2026); tarvittaessa jako k350.")
    s(f"- Väli- ja harjapalkkien kannakkeisiin hirsipäätyyn tarvitaan vähintään {r1['K1_pultit']} läpipulttia M16 "
      "8.8 / kannake (hirren paksuus " + f"{O('t_hirsi'):.0f}" + " mm, kannakkeiden kohdalla hirttä – tilaajan tieto 11.12.).")
    w = r1["taipumat"]["välipalkki"]
    s(f"- Välipalkin taipuma lasiseinän asennuksen jälkeen ≈ {w['wfin'] - w['wG']:.0f} mm → lasiseinän ja "
      f"liukuoven yläliitokseen liikevara ≥ {math.ceil((w['wfin'] - w['wG'] + 3) / 5) * 5:.0f} mm.")
    s("- Katossa mitoittaa vasan räystäsulokkeen taipuma; se riittää s_k ≤ 3,0 kN/m² asti. "
      "Suuremmalla lumikuormalla vasajako k600 tai vasa 48x123.")
    s("- Kevyt valokate ei riitä painoksi tuulen nostoa vastaan: kaikki liitokset katteesta perustuksiin "
      "ankkuroidaan nostolle (kattotuoliankkurit, pilarihatut, pilarikengät, anturoiden paino).")
    ap = r1["anturapalkki"]
    s(f"- Perustukset (arkki 4): pohja on valmis routaeristetty sorapatja (XPS 100 + murske 150), joten syviä "
      "anturoita ei tehdä. Pilarit U-muotoisella teräsbetonisella T-anturapalkilla: jalka "
      f"{ap['bj']:.0f}x{ap['hj']:.0f} eristeen päällä murskeen alla, näkyvä varsi {ap['bv']:.0f}x{ap['hv']:.0f} "
      "lattian reunan sisäpuolella (takalinjalla seinän ulkopinnan tasossa) – mikään perustuksen näkyvä osa ei "
      "tule lattian reunan yli (muutos 26.11.). Palkin paino vastustaa tuulen nostoa, vetotankojen voimat "
      "kumoutuvat päätypalkissa. Lattian välituet: harkot 400x400x100 upotettuina murskeen alle + säädettävät "
      "teräsjalat. Sorapatja ja eriste ulottuvat riittävän kauas (tilaajan tieto); eriste Finnfoam F-300.")
    s("- Lattian pituuspalkit siirretty pilarilinjoihin (y −8 / 1046 / 2100 / 3154 / 4208 + etulattian "
      "etureuna), jotta pilari ja palkki tukeutuvat samaan anturaan; palkki katkaistaan pilarin kohdalla.")
    s("- **Pituuspalkit yksinkertaisiksi 48x123** (12.12.2026, ennen 2x48x123): taivutus, leikkaus, taipuma ja "
      "tukipaine teräsjalan päällä riittävät (L7–L10). Poikkipalkkien palkkikengät pituuspalkin molemmin puolin: "
      "vastakkaisten kenkien naulat eivät saa osua toisiinsa (ankkurinaula 4,0x35 tai kengät porrastettuina "
      "naulareikien mukaan); säädettävän jalan U-kenkä 48 leveälle palkille.")
    s()
    s("## 6 Lähtötiedot ja avoimet tuotevalinnat")
    s()
    s("Saatu 11.–12.12.2026: Äänekoski (s_k = 2,5 kN/m²), hirsipäädyssä kannakkeiden kohdalla hirttä, hirsi 150 mm, "
      "laattojen paksuus ja kunto kunnossa, tiskiallas ja vesipiste takanurkkaan J-päädyn viereen (kevyt, ei "
      "omaa perustusta), harmaavesien käsittely toteutettu. Tontti on suojaisessa pohjoiseen avautuvassa lahdessa; "
      "pohjoistuuli pääsee veden yli rakennukseen → maastoluokka I säilytetään. Nykyisen katon räystään korko "
      "etunurkassa säädetään työmaalla.")
    s()
    s("Tarkennetaan tuotevalinnan yhteydessä:")
    s()
    s("1. Valokatteen tuote (alustavasti polykarbonaattiprofiililevy) → ruodejako, omapaino, kiinnitys (nosto).")
    s("2. Lasitus- ja liukuovijärjestelmä (alustavasti alumiinikehyksinen, 3-ratainen pääty) → taipumarajat, "
      "liikevarat, karmien kiinnitys.")
    s("3. Ankkureiden ja betoniruuvien tuotteet → ETA-arvot (K4, K5).")
    s()
    s("## 7 Työmaata koskevat ohjeet")
    s()
    s("- Keittiökaton liittymä nykyisen katon räystääseen (suunniteltu rako 40 mm, mitattuna n. 60 mm) "
      "tarkistetaan ja säädetään työmaalla; vesipelti liittymään.")
    s("- Pilarit ja palkit tuetaan väliaikaisesti vinotuin, kunnes tuulisiteet, vetotangot ja takaseinän "
      "levytys on asennettu ja kaikki ankkuroinnit tehty.")
    s("- Sorapatjan XPS-eristettä ei saa rikkoa eikä kuormittaa pistemäisesti: murske poistetaan anturapalkin "
      "jalan ja harkkojen kohdalta varoen eristeen pintaan asti, eristeen päälle muovikalvo, valun jälkeen "
      "murske palautetaan jalan ja harkkojen päälle (50 mm).")
    s("- Puuosat eivät saa olla maakosketuksessa; pilarin alapään ja anturan väliin pilarikenkä (rako ≥ 20 mm).")
    s("- Hirsipäädyn kiinnityskohdat avataan ja hirren kunto tarkistetaan ennen kannakkeiden asennusta.")
    return s


def main():
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    os.makedirs(OUT_DIR, exist_ok=True)
    sk = O("sk")
    rap, tul = mitoita("VE2", sk)                                    # valittu VE2A
    tulokset = (rap, tul)
    p = os.path.join(OUT_DIR, "statiikkalaskelma.md")
    with open(p, "w", encoding="utf-8") as f:
        f.write("\n".join(rap.rivit) + "\n")
    print("saved", p)
    herkkyys = []
    for s_k in (2.0, 2.5, 2.75, 3.0, 3.5):
        rap_, _ = mitoita("VE2", s_k)
        herkkyys.append((s_k, max(t["ka"] for t in rap_.tarkistukset if t["tunnus"][0] in "VPRC")))
    sel = selostus(tulokset, herkkyys)
    p = os.path.join(OUT_DIR, "rakenneselostus.md")
    with open(p, "w", encoding="utf-8") as f:
        f.write("\n".join(sel.rivit) + "\n")
    print("saved", p)
    for t in rap.tarkistukset:
        print(f"VE2A {t['tunnus']:3s} {t['ka'] * 100:5.0f} %  {t['kohde']}")


if __name__ == "__main__":
    main()
