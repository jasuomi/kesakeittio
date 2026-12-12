"""Puutavara-, kiinnike- ja materiaaliluettelo (VE2A) piirustusten geometriasta.

Kutsutaan build_kesakeittio.py:n lopusta: kirjoita(g, ST), jossa g = piirustusskriptin globaalit
(sama geometria kuin arkeilla 1-4) ja ST = statiikka.mitoita()-tulokset. Tuottaa
  rakennesuunnitelma/materiaaliluettelo.md   (luettava luettelo)
  rakennesuunnitelma/materiaaliluettelo.csv  (taulukkolaskentaan, ; -erotin)
Määrät ovat suunnitelman nettomääriä + ilmoitettu hukka; tilauspituudet sahatavaran vakiopituuksina.
"""
import csv
import math
import os
from collections import OrderedDict

PITUUDET = [round(1.8 + 0.3 * i, 1) for i in range(15)]          # 1,8 ... 6,0 m (sahatavaran vakiopituudet)
HUKKA_LAUTA = 0.10


def tilaus(L):
    """pienin vakiopituus, johon kappale L (mm) mahtuu (+20 mm katkaisuvara); None jos > 6,0 m"""
    for p in PITUUDET:
        if p * 1000 >= L + 20:
            return p
    return None


def pakkaa(palat, sahaus=5):
    """first-fit decreasing: kappaleet (mm) vakiopituuksiin; palauttaa {tilauspituus m tai None: kpl}"""
    aihiot = []                                                    # [kapasiteetti mm, käytetty mm]
    erikois = 0
    for L in sorted(palat, reverse=True):
        t = tilaus(L)
        if t is None:
            erikois += 1
            continue
        for b in aihiot:
            if b[0] - b[1] >= L + sahaus:
                b[1] += L + sahaus
                break
        else:
            aihiot.append([max(t, 4.8) * 1000 if L < 2400 else t * 1000, L + sahaus])
    tulos = {}
    for cap, used in aihiot:
        t = tilaus(used)
        tulos[t] = tulos.get(t, 0) + 1
    if erikois:
        tulos[None] = erikois
    return tulos


def pala(L, maxL=6000):
    """jaa pitkä kappale yhtä pitkiin osiin (jatkos tuella)"""
    n = max(1, math.ceil((L + 20) / maxL))
    return [L / n] * n


def poly_ala(pts):
    return abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]))) / 2


def poly_piiri(pts):
    return sum(math.dist(a, b) for a, b in zip(pts, pts[1:] + pts[:1]))


class Luettelo:
    def __init__(self):
        self.puu = []           # (ryhmä, osa, dim, laatu, L mm, kpl, huom)
        self.muut = OrderedDict()   # ryhmä -> [(nimike, määrä, yksikkö, huom)]

    def p(self, ryhma, osa, dim, laatu, L, kpl=1, huom=""):
        self.puu.append((ryhma, osa, dim, laatu, round(L), kpl, huom))

    def m(self, ryhma, nimike, maara, yks, huom=""):
        self.muut.setdefault(ryhma, []).append((nimike, maara, yks, huom))


def kirjoita(g, ST):
    import statiikka as st
    O = st.O
    LU = Luettelo()
    P, COS = g.P, g.COS
    lii = ST["liitokset"]

    # ================================================================ LATTIA
    R = "1 Lattia (painekyllästetty, AB-luokka)"
    # kansilaudat 28x120 riveittäin (y = rivin alareuna, kuten 3D-mallissa)
    rivit, y = [], g.FY0
    betoni_paat = 0
    while y < g.FY1 - 1:
        if y < g.FACE_B:
            x0 = g.STRIP_X0
        elif g.TER_CUT and g.GW_Y - 45 <= y < g.TSLAB_Y1:
            x0 = g.WALL_J                                           # katkaistun terassin kohta betonin päällä
            betoni_paat += 1
        elif y < g.TSLAB_Y1:
            x0 = g.SLAB_X1
        else:
            x0 = g.WALL_J
        rivit.append((y, min(y + 120, g.FY1) - y, g.KX1 - x0))
        y += 125
    kansi_jm = 0.0
    for _, w, L in rivit:
        for l_ in pala(L):
            LU.p(R, "kansilauta", "28x120", "kyll. AB, terassilauta", l_, 1,
                 "" if w >= 119 else f"halkaistu leveyteen {w:.0f}")
        kansi_jm += L / 1000
    n_rivi = len(rivit)
    ruuvit_kansi = sum(2 * (math.ceil(L / g.CROSS_CC) + 1) for _, _, L in rivit)

    # pituuspalkit 2x48x123 pilarilinjoissa, katkaistaan pilarin kohdalla
    pil_linjalla = {g.PF: list(g.PXF), g.PR: list(g.PXR)}
    for yy in g.PY_END[1:-1]:
        pil_linjalla[yy] = [g.X_OUT]
    naulat_pp = 0
    for yy in g.LONG_Y:
        x0 = g.WALL_J if yy > g.TSLAB_Y1 else (g.STRIP_X0 if yy < g.FACE_B else g.SLAB_X1)
        katkot = sorted(pil_linjalla.get(yy, []))
        osat, a = [], x0
        for px in katkot:
            osat.append((a, px - P / 2))
            a = px + P / 2
        osat.append((a, g.KX1))
        if yy < g.FACE_B:                                           # etulattian etureuna: jatkos anturalla X_IN
            osat = [(x0, g.X_IN), (g.X_IN, g.KX1)]
        for a, b in osat:
            if b - a > 30:
                LU.p(R, "pituuspalkki (2 kpl rinnakkain)", "48x123", "kyll. AB, C24", b - a, 2, f"linja y {yy:.0f}")
                naulat_pp += 2 * math.ceil((b - a) / 300)
    LU.p(R, "etuseinälinjan palkki laatan reunaan", "48x123", "kyll. AB, C24", g.SLAB_X1 - g.STRIP_X0, 1,
         "y −113…−65, kiinnitys K5 k ≤ 1200")
    LU.p(R, "terassilaatan takareunan palkki", "48x123", "kyll. AB, C24", g.SLAB_X1 - g.WALL_J, 1,
         "y 1675, 2 x K5")
    # poikkipalkit 48x123 k500
    xs = [g.SLAB_X1 + 24 + i * g.CROSS_CC for i in range(int((g.KX1 - g.SLAB_X1 - 48) / g.CROSS_CC) + 1)]
    if g.KX1 - 24 - xs[-1] > 100:
        xs.append(g.KX1 - 24)
    xs_rear = [g.WALL_J + 24, (g.WALL_J + g.SLAB_X1) / 2 + 12]
    n_poikki = 0
    for a, b in zip(g.LONG_Y, g.LONG_Y[1:]):
        LU.p(R, "poikkipalkki", "48x123", "kyll. AB, C24", b - a - 96, len(xs), f"väli y {a:.0f}…{b:.0f}")
        n_poikki += len(xs)
        if b > g.TSLAB_Y1:
            lo = a + 48 if a > g.TSLAB_Y1 else g.TSLAB_Y1 + 48
            LU.p(R, "poikkipalkki (seinälinja J … laatan pääty)", "48x123", "kyll. AB, C24", b - 48 - lo,
                 len(xs_rear), f"väli y {lo:.0f}…{b - 48:.0f}")
            n_poikki += len(xs_rear)
    x, n_s = g.STRIP_X0 + 24, 0
    while x < g.SLAB_X1:
        n_s += 1
        x += g.CROSS_CC
    LU.p(R, "poikkipalkki etulattia", "48x123", "kyll. AB, C24", (g.STRIP_REAR - 24) - (g.LONG_Y[0] + 48), n_s,
         "etuseinän edessä x 2430…6305")
    n_poikki += n_s

    # ================================================================ RUNKO JA KATTO
    R = "2 Runko ja katto"
    pil_ala = O("pilari_ala")
    for nimi, xs_, yy, h in (("etureunan pilari", g.PXF, g.PF, g.EDGE_B), ("takareunan pilari", g.PXR, g.PR, g.EDGE_B)):
        LU.p(R, nimi, "115x115", "liimapuu GL30c", g.beam_top(yy) - h - 8 - pil_ala, len(xs_), "hatun pohjalevy 8, kenkä −0,100")
    for yy in g.PY_END[1:-1]:
        LU.p(R, f"päätypilari y {yy:.0f}", "115x115", "liimapuu GL30c", g.beam_top(yy) - g.PURL_B - 8 - pil_ala, 1,
             "väli-/harjapalkin alla")
    LU.p(R, "väli- ja harjapalkki", "90x225", "liimapuu GL30c", g.RX1 - 48 - g.BEAM_X0, 3,
         "kannake hirsipäätyyn K1, pää 90 mm kannakkeesta")
    LU.p(R, "reunapalkki", "48x123", "C24 höylätty", g.RX1 - 48 - g.EDGE_X0, 2, "etu- ja takareuna")
    L_vasa = (g.YC - g.EAVE_Y0) / COS + 60
    LU.p(R, "vasa (lappeittain, jatkos harjalla)", "48x98", "C24 mitallistettu", L_vasa, 2 * len(g.RAFT_X),
         f"{len(g.RAFT_X)} vasaparia k900, lintulovet 30")
    n_ruode = 7                                                     # / lape, jako n. 475 (statiikka: 22x100 ≤ 587)
    LU.p(R, "ruode", "22x100", "UTS, lappeellaan", g.RX1 - g.RX0, 2 * n_ruode,
         "7 / lape, jako n. 475 (katteen ohje)")
    LU.p(R, "räystäslauta / otsalauta", "22x150", "höylätty, maalattava", g.RX1 - g.RX0, 2, "pitkät räystäät")
    LU.p(R, "päätyräystään otsalauta", "22x150", "höylätty, maalattava", (g.YC - g.EAVE_Y0) / COS + 50, 2,
         "x 9965")
    LU.p(R, "1. vasan välikappale", "48x98", "C24", 100, 2, "y 1350 ja 2850, kiilat")

    # päädyn ylätuki ja umpilaudoitettu päätykolmio
    R = "3 Pääty: ylätuki ja päätykolmio"
    hdr0, hdr1 = g.GD_HDR
    LU.p(R, "ylätuki (liukuovien yläkisko)", "48x98", "C24", g.GD_Y1 - g.TRI_Y0, 1, "pilarien ulkopinnassa")
    under = lambda yy: g.ktop(yy) - g.ROOF_BUILD                    # noqa: E731
    top = g.kolmio_top(under)
    palkit = [(yb, g.BW_OF[h] / 2) for yb, h, _ in g.BEAMS[1:-1]]
    # yläjuoksu lappeen suuntaan palkkien väliin (vasojen alapinnan tasossa, kiinnitys palkkien kylkeen)
    rajat = [g.TRI_Y0] + [v for yb, hw in palkit for v in (yb - hw, yb + hw)] + [g.TRI_Y1]
    for a, b in zip(rajat[::2], rajat[1::2]):
        LU.p(R, "kolmion yläjuoksu lappeen suuntaan", "48x98", "C24", (b - a) / COS, 1,
             "palkkien väliin, kulmaraudat palkkien kylkeen")
    tolpat = []
    yy = g.TRI_Y0 + 24
    while yy < g.TRI_Y1:
        if all(abs(yy - yb) > hw + 30 for yb, hw in palkit):
            h_ = top(yy) - hdr1 - 98                                # yläjuoksun alapintaan
            if h_ > 120:
                tolpat.append(h_)
        yy += 600
    for h_ in tolpat:
        LU.p(R, "kolmion tolppa (lappeellaan)", "48x98", "C24", h_, 1, "k600, vinot yläpäät")
    n_rima, z_r = 0, hdr0 + 49
    while True:
        hw = (g.K_RIDGE - g.ROOF_BUILD - (z_r + 50)) / g.TAN
        if hw < 150:
            break
        Lr = min(g.YC + hw, g.TRI_Y1) - max(g.YC - hw, g.TRI_Y0)
        LU.p(R, "naulausrima (vaaka)", "22x100", "UTS, lappeellaan", Lr, 1, f"z {z_r:.0f}")
        n_rima += 1
        z_r += 600
    # kolmion pinta-ala (ylätuen yläpinnasta vasojen / palkkien alapintaan)
    ala_k, dy = 0.0, 10
    yy = g.TRI_Y0
    while yy < g.TRI_Y1:
        ala_k += max(0.0, top(yy + dy / 2) - hdr1) * dy
        yy += dy
    ala_k /= 1e6
    jm_k = ala_k * 1000 / 120 * (1 + HUKKA_LAUTA)
    LU.m("4 Levyt ja verhoukset", "päätykolmion aluslauta 22x100 pysty, k120", round(jm_k), "jm",
         f"kolmio {ala_k:.1f} m², UYL / UTV, pohjamaalattu")
    LU.m("4 Levyt ja verhoukset", "päätykolmion peiterima 22x50 pysty, k120", round(jm_k), "jm", "")
    LU.m("4 Levyt ja verhoukset", "vesipelti ylätuen ja yläkiskon päälle", round((g.GD_Y1 - g.TRI_Y0) / 1000 + 0.3, 1),
         "m", "taivutettu, leveys n. 150")

    # takaseinä
    R = "5 Takaseinä (umpi)"
    rear_top = g.beam_top(g.PR)
    stud_top = rear_top - g.EDGE_B
    rear_x1 = g.X_OUT + P / 2                                       # takaseinä päätypilarin ulkopintaan
    LU.p(R, "aloitustolppa hirsiä vasten", "48x98", "C24", stud_top, 1, "x 5630")
    n_t = 0
    x = g.LOG_END + 600
    while x < rear_x1 - 60:
        if all(abs(px - x) > 110 for px in g.PX):
            n_t += 1
        x += 600
    LU.p(R, "rankatolppa", "48x98", "C24", stud_top - 96, n_t, "k600 (ei pilarien kohdalla)")
    for l_ in pala(g.X_OUT - P / 2 - g.LOG_END, 4800):
        LU.p(R, "alajuoksu (lattian päällä)", "48x98", "kyll. AB, C24", l_, 1, "bitumikermi alle")
        LU.p(R, "yläjuoksu", "48x98", "C24", l_, 1, "")
    LU.p(R, "taustapuu tiskipöydälle ja hanalle", "48x98", "C24", 552, 3, "tolppien väliin, h 900 / 1100 / 1400")
    L_seina = (rear_x1 - g.LOG_END) / 1000
    h_seina = rear_top / 1000
    ala_s = L_seina * h_seina
    LU.m("4 Levyt ja verhoukset", "havuvaneri 12 mm (jäykistys) 1200x2700", math.ceil(L_seina / 1.2) * math.ceil(h_seina / 2.7),
         "kpl", f"takaseinä {L_seina:.2f} x {h_seina:.2f} m = {ala_s:.1f} m²")
    LU.m("4 Levyt ja verhoukset", "koolausrima 22x50 pysty k600 (tuuletusrako)", round((math.ceil(L_seina / 0.6) + 1) * h_seina, 1),
         "jm", "suositus: verhous ei suoraan vaneriin")
    LU.m("4 Levyt ja verhoukset", "ulkoverhouslauta vaaka 22x120 (peittävä n. 100)", round(ala_s * 10 * (1 + HUKKA_LAUTA)),
         "jm", "UTV/UYL, pohjamaalattu")

    # lasiseinä
    R = "6 Lasiseinä (y 1046)"
    LU.p(R, "karmitolppa / aloitustolppa", "90x90", "liimapuu GL30c", g.PURL_BOT - 21 - g.FLOOR_TOP, 3,
         "1 J-päätyä vasten + 2 moduulien välissä")

    # ================================================================ TERÄSOSAT
    T = "7 Teräsosat (valmistettavat, S355, kuumasinkitty)"
    n_GLpil, n_repil = len(g.PY_END) - 2, len(g.PXF) + len(g.PXR)
    LU.m(T, "K1 kannake hirsipäätyyn: taustalevy 200x310x10 + hylly + sivulevyt 2 x 130x150x6, hitsit a4", 3, "kpl",
         "detaljit 5.1–5.2")
    LU.m(T, "K1 aluslevy 60x60x6 (hirren sisäpinta)", 3 * 4, "kpl", "")
    LU.m(T, "K3 pilarihattu GL-palkille: pohjalevy 130x130x8 + sivulevyt 6", n_GLpil, "kpl", "detalji 5.3")
    LU.m(T, "K3 pilarihattu reunapalkille: pohjalevy + sivulevyt 6", n_repil, "kpl", "detalji 6.1")
    LU.m(T, "K4 pilarikenkä: pohjalevy 160x100x10 + keskilevy 8", n_repil + n_GLpil, "kpl", "detaljit 6.3–6.4")
    n_K5 = 7 + 4
    LU.m(T, "K5 kulmateräs L100x100x8, pituus 120", n_K5, "kpl", "detalji 7.1 (7) + etuseinälinjan palkki (4)")
    n_rod = 2 * len(g.ROD_BAYS)
    LU.m(T, "vetotangon päälevy 80x160x8 + korvake", 2 * n_rod, "kpl", "detalji 7.2")
    LU.m(T, "välikappaleen kulmalevy 6 mm", 2, "kpl", "detalji 7.5")
    LU.m(T, "takareunapalkin nurkkalevy 6 mm (E/J-hirsinurkka)", 1, "kpl", "")
    LU.m(T, "lasiseinän U-profiili 100x60x5", round((g.GW_X1 - g.WALL_J) / 1000 + 0.1, 1), "m", "detalji 7.3")
    LU.m(T, "kolmion yläjuoksun kulmarauta 90x90x40 (vakiotuote)", 2 * len(rajat[::2]), "kpl", "")

    # ================================================================ KIINNIKKEET
    K = "8 Kiinnikkeet (kuumasinkitty tai ruostumaton)"
    LU.m(K, "pultti M16x200 8.8 HDG + mutteri + aluslevy (K1, hirren läpi)", 12, "kpl",
         f"hirsi {O('t_hirsi')} mm; tarkistetaan työmaalla")
    LU.m(K, "pultti M12x130 8.8 HDG + 2 aluslevyä + mutteri (palkin läpi K1, K3)", 2 * 3 + 2 * n_GLpil, "kpl", "")
    LU.m(K, "pultti M12x150 8.8 HDG + 2 aluslevyä + mutteri (pilarin läpi K3, vetotangon päät)",
         2 * (n_repil + n_GLpil) + 2 * 2 * n_rod, "kpl", "")
    LU.m(K, "pultti M12x140 8.8 HDG + 2 aluslevyä + mutteri (pilarikenkä K4)", 2 * (n_repil + n_GLpil), "kpl", "")
    LU.m(K, "pultti M10x80 8.8 HDG + aluslevyt + mutteri (reunapalkin hattu)", n_repil, "kpl", "")
    LU.m(K, "kierretanko M12 8.8 HDG, pituus 170 + mutteri + aluslevy (kemiallinen ankkuri K4)",
         2 * (n_repil + n_GLpil), "kpl", "h_ef ≥ 110")
    LU.m(K, "injektiomassa (epoksi/vinyyliesteri), patruuna n. 300–400 ml", 1, "kpl",
         "esim. Fischer FIS EM Plus tai Hilti HIT-RE 500 V4; ks. kohta 10")
    LU.m(K, "betoniruuvi ø10, h_ef ≥ 60 (K5)", 2 * n_K5, "kpl", "esim. Hilti HUS4-H 10 tai Fischer FBS II 10")
    LU.m(K, "betoniruuvi ø6x60 kansilaudan päihin laatan kohdalla", 2 * 2 * betoni_paat, "kpl", "+ kumialuslevyt")
    LU.m(K, "ruuvi 6x60 (K5 kulmateräs palkkiin)", 4 * n_K5, "kpl", "")
    LU.m(K, "ruuvi 8x160 (ylätuki pilariin)", 2 * len(g.PY_END), "kpl", "kanta ≥ 20")
    LU.m(K, "ruuvi 8x120 (välikappaleet, nurkkalevy)", 2 * 2 + 4, "kpl", "")
    LU.m(K, "vetotanko M12 kierretanko (4.6) HDG + 2 haarukkapäätä + kiristin", n_rod, "kpl",
         f"päädyn uloimmat välit, F_Ed {ST['F_tanko'] / 1000:.1f} kN")
    # kattotuoliankkurit: GL-palkeilla molemmin puolin, reunapalkilla 1; 1. vasa ei reunapalkeilla
    n_vasa = len(g.RAFT_X)
    n_reuna = sum(1 for x in g.RAFT_X if x > g.EDGE_X0)
    n_ank = 2 * n_vasa * 3 + 2 * n_reuna
    LU.m(K, "kattotuoliankkuri (K2), nostokestävyys ≥ 1,4 kN", n_ank, "kpl",
         "GL-palkeilla 2 / risteys, reunapalkeilla 1")
    n_strap = 8
    dx = (g.BR_X1 - g.BR_X0) / 2
    L_strap = math.hypot(dx, (g.YC - 30 - g.PF) / COS) + 300
    LU.m(K, "teräsvanne 40x2 rei'itetty (tuulisiteet)", round(n_strap * L_strap / 1000 + 1, 1), "m",
         f"{n_strap} sidettä à {L_strap / 1000:.2f} m")
    LU.m(K, "vanteen kiristin", n_strap, "kpl", "")
    LU.m(K, "naulalevy harjalle (vasapari molemmin puolin)", 2 * n_vasa, "kpl", "esim. 100x200")
    n_side = ST.get("n_naula_side", 4)
    n_nail_anc = 8 * n_ank + n_strap * (2 * n_side + 2 * 3) + 2 * n_vasa * 16 + 2 * len(rajat[::2]) * 8 + 2 * n_poikki * 10
    LU.m(K, "ankkurinaula 4,0x40", n_nail_anc, "kpl",
         "ankkurit 8/kpl, siteet, naulalevyt, kulmaraudat, palkkikengät")
    LU.m(K, "palkkikenkä 48x120", 2 * n_poikki, "kpl", "poikkipalkkien päät")
    LU.m(K, "terassiruuvi 4,2x55 ruostumaton (A2/A4)", round(ruuvit_kansi * 1.05), "kpl", "2 / lauta / poikkipalkki")
    LU.m(K, "kuumasinkitty naula 3,1x90 (pituuspalkkien yhdistäminen, rungot)", naulat_pp + 400, "kpl",
         "pituuspalkit 2 riviä k300 + tolpat ja juoksut")
    LU.m(K, "ruuvi 5x70 C4 (ruoteet vasoihin)", 2 * 2 * n_ruode * n_vasa, "kpl", "2 / risteys")
    jm_verh = jm_k * 2 + ala_s * 10
    LU.m(K, "ulkoverhousnaula / -ruuvi ruostumaton 2,5x60", round(jm_verh / 0.6 * 1.1), "kpl", "1 / lauta / rima")
    LU.m(K, "valokatteen kateruuvi tiivisteellä (n. 8 / m²)", round(2 * (g.RX1 - g.RX0) * (g.YC - g.EAVE_Y0) / COS / 1e6 * 8),
         "kpl", "määrä valmistajan ohjeen mukaan")

    # ================================================================ PERUSTUKSET
    B = "9 Perustukset (betoni C25/30 XC2/XF1, A500HW)"
    AP = ST["anturapalkki"]
    L_AP = sum(AP["linjat"].values()) / 1000
    V_jalka = poly_ala(g.UJ) * g.HJ / 1e9
    V_varsi = poly_ala(g.U) * g.HV / 1e9
    n_h = len(g.h_pts)
    V_h = n_h * g.HB ** 2 * 100 / 1e9
    LU.m(B, "betoni T-anturapalkki (jalka + varsi)", round((V_jalka + V_varsi) * 1.1, 2), "m³",
         f"jalka {V_jalka:.2f} + varsi {V_varsi:.2f} m³ + 10 %, palkki {L_AP:.1f} m")
    LU.m(B, f"harkko {g.HB}x{g.HB}x100 (valettu tai valmis betonilaatta)", n_h, "kpl",
         f"valettuna {V_h:.2f} m³")
    t12 = 4 * L_AP * 1.15
    t10 = math.ceil(L_AP / 0.2) * (g.AJ - 70) / 1000
    t8 = math.ceil(L_AP / 0.3) * (2 * (g.AV - 70) + 2 * (g.HV + g.HJ - 70) + 100) / 1000
    LU.m(B, "harjateräs T12 (2 varressa + 2 jalassa, limitykset 600)", round(t12), "m", f"n. {t12 * 0.888:.0f} kg")
    LU.m(B, "harjateräs T10 k200 poikittain jalassa", round(t10), "m", f"n. {t10 * 0.617:.0f} kg")
    LU.m(B, "harjateräs T8 hakaset k300", round(t8), "m", f"n. {t8 * 0.395:.0f} kg")
    LU.m(B, "säädettävä teräsjalka (harkon päälle)", n_h, "kpl", "kuumasinkitty, säätö n. 100–150")
    LU.m(B, "muovikalvo 0,2 mm eristeen päälle", math.ceil((poly_ala(g.UJ) / 1e6 + n_h * 0.16) * 1.3), "m²", "")
    LU.m(B, "muottilauta / -vaneri", math.ceil((poly_piiri(g.U) * g.HV + poly_piiri(g.UJ) * g.HJ) / 1e6 * 1.1), "m²",
         "varren ja jalan sivut")
    LU.m(B, "bitumikermi pituuspalkkien alle (kaista 150)", round(L_AP + 1), "m", "")
    LU.m(B, "välikekivet / raudoitustuet", math.ceil(L_AP / 0.5), "kpl", "")

    # ================================================================ HANKITTAVAT JÄRJESTELMÄT
    H = "10 Hankittavat järjestelmät (alustavat tuotevalinnat 11.12.2026)"
    ala_k_m2 = 2 * (g.RX1 - g.RX0) * (g.YC - g.EAVE_Y0) / COS / 1e6
    LU.m(H, "valokate: polykarbonaattiprofiililevy 0,8–1,0 mm, aalto 76/18, UV-suojattu (esim. Palram Suntuf)",
         round(ala_k_m2, 1), "m²",
         f"levyt 3,0 m, {math.ceil((g.RX1 - g.RX0) / 1000)} / lape (hyötyleveys n. 1 m); ruodejako n. 475 "
         "– tarkistetaan valmistajan taulukosta lumikuormalle 2,0 kN/m²")
    LU.m(H, "valokatteen harjaprofiili, päätylistat, täytekappaleet", 1, "erä", f"harja {(g.RX1 - g.RX0) / 1000:.1f} m")
    LU.m(H, "lasiseinä: 3 moduulia, karkaistu turvalasi, keskellä liukuovi", 1, "erä",
         f"aukko n. {round(g.GW_MOD)} x {round(g.GW_DOOR_TOP - g.FLOOR_TOP - 10)}, alumiinikehys")
    LU.m(H, "päädyn liukulasiovet: 4 lehteä, 3-ratainen ala- ja yläkisko (alumiini)", 1, "erä",
         f"leveys {(g.GD_Y1 - g.GD_Y0) / 1000:.2f} m, korkeus n. {(g.GD_TOP - g.FLOOR_TOP) / 1000:.2f} m, "
         f"alakisko ≤ {g.GABLE_IN - 20} leveä")
    LU.m(H, "tiskiallas, hana ja kesävesiliitäntä (tyhjennettävä) + harmaavesiviemäri", 1, "erä",
         "takanurkka J-päädyn vieressä; viemäröinti selvitetään (lupa)")

    # ================================================================ KOONTI JA TULOSTUS
    koonti = OrderedDict()
    for ryhma, osa, dim, laatu, L, kpl, huom in LU.puu:
        koonti.setdefault((dim, laatu), []).extend([L] * kpl)
    # samanlaiset kappaleet yhdelle riville
    rivit_p = OrderedDict()
    for ryhma, osa, dim, laatu, L, kpl, huom in LU.puu:
        k = (ryhma, osa, dim, laatu, L, huom)
        rivit_p[k] = rivit_p.get(k, 0) + kpl

    out = os.path.join(g.ROOT, "rakennesuunnitelma")
    md = []
    a = md.append
    a("# Kesäkeittiö VE2A – puutavara-, kiinnike- ja materiaaliluettelo")
    a("")
    a(f"Luonnos {st.PVM}. Lasketaan piirustusten geometriasta (`skriptit/luettelo.py`, ajetaan "
      "`build_kesakeittio.py`:n mukana) – päivittyy, kun suunnitelma muuttuu. Mitat mm, tilauspituudet m.")
    a("")
    a("**Huom.** Määrät ovat suunnitelman mukaisia nettomääriä; kappalepituudet ovat katkaisumittoja ja "
      "tarkistetaan työmaalla ennen sahausta (erityisesti pilarit, vinot päät ja hirsipäädyn liittymät). "
      "Laudoituksiin on lisätty 10 % hukkaa, sahatavaran tilauspituuksiin ei. Tuotteet ovat alustavia "
      "esimerkkejä; vastaavan tuotteen saa käyttää, kun sen arvot täyttävät statiikkalaskelman vaatimukset.")
    a("")
    a("## A Tilattava puutavara (koonti)")
    a("")
    a("| dimensio | laatu | yhteensä jm | tilauspituudet (kpl x m) |")
    a("|---|---|---|---|")
    for (dim, laatu), palat in koonti.items():
        pk = pakkaa(palat)
        tp = ", ".join(f"{n} x {p:.1f}".replace(".", ",") if p else f"{n} x mittatilaus"
                       for p, n in sorted(pk.items(), key=lambda q: (q[0] is None, q[0] or 0)))
        a(f"| {dim} | {laatu} | " + f"{sum(palat) / 1000:.1f}".replace(".", ",") + f" | {tp} |")
    a("")
    a("## B Puuosat kappaleittain")
    a("")
    ryh = None
    for (ryhma, osa, dim, laatu, L, huom), kpl in rivit_p.items():
        if ryhma != ryh:
            if ryh is not None:
                a("")
            a(f"### {ryhma}")
            a("")
            a("| osa | dimensio | laatu | katkaisupituus mm | kpl | huom |")
            a("|---|---|---|---|---|---|")
            ryh = ryhma
        a(f"| {osa} | {dim} | {laatu} | {L} | {kpl} | {huom} |")
    a("")
    for ryhma, rivit_ in LU.muut.items():
        a(f"## {ryhma}")
        a("")
        a("| nimike | määrä | yks. | huom |")
        a("|---|---|---|---|")
        for nimike, maara, yks, huom in rivit_:
            mm = f"{maara}".replace(".", ",")
            a(f"| {nimike} | {mm} | {yks} | {huom} |")
        a("")
    a("## Käyttöasteet ja edellytykset (statiikkalaskelma)")
    a("")
    a(f"- Lumikuorma s_k = {O('sk')} kN/m² (Äänekoski), hirsi {O('t_hirsi')} mm. Liitosten suurin käyttöaste "
      f"K4 pilarikenkä {lii['K4'] * 100:.0f} %; K5 betoniruuvit {lii['K5'] * 100:.0f} %; kattotuoliankkuri "
      f"{lii['K2'] * 100:.0f} %.")
    a("- Kemiallisen ankkurin sidoslujuus τ_Rk,cr ≥ 7 MPa (M12, halkeillut C25/30) ja betoniruuvin "
      "N_Rd ≥ 3,0 / V_Rd ≥ 4,0 kN tarkistetaan valitun tuotteen ETA-arvoista.")
    a("- Kansilaudoitus k500 on hyväksytty poikkeama (pistekuorma), ks. rakenneselostus.")
    a("- Tiskiallas: pöytä takaseinää vasten J-päädyn nurkassa; vesi- ja viemäriläpiviennit lattiasta "
      "poikkipalkkien väliin (k500), ei palkkien läpi. Kaapiston kuorma (≤ 1,5 kN) jakautuu lattialle.")
    open(os.path.join(out, "materiaaliluettelo.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    with open(os.path.join(out, "materiaaliluettelo.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["ryhmä", "osa / nimike", "dimensio", "laatu", "pituus mm", "määrä", "yks.", "huom"])
        for (ryhma, osa, dim, laatu, L, huom), kpl in rivit_p.items():
            w.writerow([ryhma, osa, dim, laatu, L, kpl, "kpl", huom])
        for ryhma, rivit_ in LU.muut.items():
            for nimike, maara, yks, huom in rivit_:
                w.writerow([ryhma, nimike, "", "", "", f"{maara}".replace(".", ","), yks, huom])
    print("saved materiaaliluettelo.md/.csv:", len(LU.puu), "puuriviä,",
          sum(len(v) for v in LU.muut.values()), "muuta riviä, kansirivejä", n_rivi)
    return koonti
