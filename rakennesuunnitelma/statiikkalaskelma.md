# Statiikkalaskelma – kesäkeittiö VE2A

Laadittu 12.12.2026 skriptillä `skriptit/statiikka.py`. Laskelma perustuu eurokoodeihin (SFS-EN 1990, 1991-1-1/-3/-4, 1995-1-1, 1993-1-1/-8, 1997-1) ja Suomen kansallisiin liitteisiin. Laskelma on tarkastettu 12.12.2026 (suunnittelija). Tuotekohtaiset arvot (ankkurit, betoniruuvit, valokate, liukuovet) on merkitty oletuksiksi ja tarkennetaan tuotevalinnan yhteydessä.

Vaihtoehto VE2A: lasiseinä välipalkin alla (y 1046), edessä avoin katos, etureunassa 3 pilaria (jako 1372), terassi katkaistu lasiseinän kohdalta.

## 1 Kuormat

- Seuraamusluokka CC1, K_FI = 1.0. Murtorajatila: max(1,35·K_FI·G ; K_FI·(1,15·G + 1,5·Q)), nosto 0,9·G – 1,5·W. ψ0 lumi 0.7, ψ2 lumi 0.2, ψ0 tuuli 0.6.
- Lumi: s_k = 2.50 kN/m², μ1 = 0,8 (α = 22,5°), C_e = C_t = 1 → **s = 2.00 kN/m²** vaakaprojektiota kohti. Lumen kinostuminen keittiökaton ja päärakennuksen katon liitoksessa jätetty huomiotta (tasoero ≈ 0,17 m, lappeet samansuuntaiset; lumi ei liu'u päärakennuksen katolta keittiökatolle).
- Tuuli: v_b = 21 m/s, maastoluokka I (z0 = 0.01 m), z = 3.43 m → c_r = 0.991, v_m = 20.8 m/s, I_v = 0.171, **q_p = 0.60 kN/m²**.
  - Katon nosto: c_p,net = -1.2 → 0.71 kN/m²; räystäsulokkeet c_p,net = -1.8 → 1.07 kN/m².
  - Seinät (pilarit, karmit): c_pe + c_pi = 1.1 → 0.65 kN/m².
- Katon omapaino 0.25 kN/m² lappeelle = 0.271 kN/m² vaakaprojektiolle; nostossa 0.10 kN/m². Palkkien ja pilarien omapaino lisätty erikseen (5 kN/m³).
- Lattia: g = 0.3 kN/m², q_k = 2.5 kN/m², Q_k = 2.0 kN. Raskaita varusteita (tulisija, pizzauuni) ei ole huomioitu – mitoitetaan erikseen, kun ne tiedetään.
- Käyttöluokat: katto, pilarit ja palkit SC2 (katettu); lattiarunko ja kansi SC3 (kyllästetty). Lumi keskipitkäaikainen, tuuli lyhytaikainen kuorma.

## 2 Ruoteet (vasaväli 900)

Ruodejako riippuu valokatteesta (valmistajan ohje). Ruode on jatkuva usean vasan yli; kuorma katon normaalin suunnassa q = (γG·g·cosα + γQ·s·cos²α)·c. Taulukossa suurin sallittu ruodejako c, kun M = 0,107·q·L² (jatkuva palkki) ja SC2:

| ruode | W mm³ | f_m,d MPa | suurin jako c mm |
|---|---|---|---|
| rima 25x50 pystyssä | 10417 | 17.1 | 727 |
| lauta 22x100 lappeellaan | 8067 | 17.8 | 587 |
| rima 32x50 pystyssä | 13333 | 17.1 | 930 |
| 48x48 | 18432 | 17.2 | 1296 |

## 3 Vasat 48x98 C24 k900

Vasa on jatkuva räystäältä harjalle: tuet reunapalkki y = -8, välipalkki y = 1046, harjapalkki y = 2100; räystäsuloke 592 mm (vaakaprojektio). Lasketaan vaakaprojektiolla (pystykuormien momentit samat); taipuma kohtisuoraan lapetta EI·cos²α.

Kuorma: γG·g = 0.28 kN/m, γQ·s = 2.70 kN/m (kenttäkuormitus kaikilla yhdistelmillä).

- vasa, taivutus: 6.81 / 14.9 MPa = **46 %** OK (M_Ed = 0.52 kNm)
- vasa, leikkaus: 0.94 / 2.29 MPa = **41 %** OK (V_Ed = 1.98 kN)
- vasa, taivutus nostossa (tuuli, SC2 lyhyt): 3.10 / 16.8 MPa = **18 %** OK (M_Ed = 0.24 kNm)
- vasa, taipuma w_fin, kenttä: 0.71 / 3.80 mm = **19 %** OK (raja L/300 (ulokkeella 2L/300))
- vasa, taipuma w_fin, räystäsuloke: 3.63 / 4.28 mm = **85 %** OK (raja L/300 (ulokkeella 2L/300))

Vasojen tukireaktiot metriä kohti (kN/m), joista palkkien pistekuormat = reaktio × vasan kuormitusleveys:

| tuki | G | S (max kenttäkuormitus) | W nosto (ylös) |
|---|---|---|---|
| reunapalkki | 0.32 | 2.52 | 1.14 |
| välipalkki | 0.29 | 2.63 | 0.67 |
| harjapalkki (yksi lape) | 0.12 | 1.01 | 0.33 |


## 4 Väli- ja harjapalkit GL30c 90x225

Tuet: teräskannake hirsipäädyssä x = 5515 ja päätypilari x = 9257.5 (jänne 3742), uloke päätyräystääseen 614. Kuormat vasoilta pistekuormina (x: kuormitusleveys): 5674: 335, 6296: 761, 7196: 900, 8096: 900, 8996: 900, 9896: 474.

**Välipalkki** (vasoilta yhdeltä lappeelta: g = 0.29 kN/m, s = 2.63 kN/m kuormitusleveydelle):

- välipalkki, taivutus (yläreuna tuettu vasoilla k900, k_crit = 1): 10.2 / 22.0 MPa = **46 %** OK (M_Ed = 7.71 kNm)
- välipalkki, leikkaus: 1.03 / 2.33 MPa = **44 %** OK (V_Ed = 9.27 kN)
- välipalkki, nosto, alareuna tukematon (λ_rel,m = 0.61, k_crit = 1.00): 1.75 / 24.8 MPa = **7 %** OK (M_Ed = 1.33 kNm)
- välipalkki, tukipaine pilarin päällä (l_ef = 115+30): 0.87 / 1.67 MPa = **52 %** OK (R = 11.4 kN)
- välipalkki, tukipaine kannakkeen hyllyllä (hylly 100 mm): 0.66 / 1.67 MPa = **40 %** OK (R = 7.7 kN)
- välipalkki, taipuma w_fin: 8.34 / 12.5 mm = **67 %** OK (w_inst,G = 0.8, w_inst,S = 5.9 mm, raja L/300)

**Harjapalkki** (vasoilta molemmilta lappeilta: g = 0.24 kN/m, s = 2.01 kN/m kuormitusleveydelle):

- harjapalkki, taivutus (yläreuna tuettu vasoilla k900, k_crit = 1): 7.85 / 22.0 MPa = **36 %** OK (M_Ed = 5.96 kNm)
- harjapalkki, leikkaus: 0.79 / 2.33 MPa = **34 %** OK (V_Ed = 7.17 kN)
- harjapalkki, nosto, alareuna tukematon (λ_rel,m = 0.61, k_crit = 1.00): 1.73 / 24.8 MPa = **7 %** OK (M_Ed = 1.31 kNm)
- harjapalkki, tukipaine pilarin päällä (l_ef = 115+30): 0.67 / 1.67 MPa = **40 %** OK (R = 8.8 kN)
- harjapalkki, tukipaine kannakkeen hyllyllä (hylly 100 mm): 0.51 / 1.67 MPa = **31 %** OK (R = 6.0 kN)
- harjapalkki, taipuma w_fin: 6.52 / 12.5 mm = **52 %** OK (w_inst,G = 0.7, w_inst,S = 4.5 mm, raja L/300)

**Palkkivaihtoehdot** (sama laskenta, suurin käyttöaste väli-/harjapalkista; yläpinnan korko pysyy, korkeampi palkki laskee alapintaa):

| palkki | taivutus KA | taipuma KA | välipalkin liike w_fin–w_G mm | alapinta alempana mm | tila |
|---|---|---|---|---|---|
| 2x48x198 C24 (alkup. luonnos) | 89 % | 108 % | 12 | 0 | ei riitä |
| 2x48x223 C24 | 71 % | 76 % | 9 | 25 | OK |
| 3x48x198 C24 | 60 % | 74 % | 8 | 0 | OK |
| GL30c 90x225 (valittu) | 46 % | 67 % | 8 | 27 | OK |
| GL30c 115x225 | 36 % | 53 % | 6 | 27 | OK |

VE2: lasiseinä on välipalkin alla. Lasiseinän yläliitokseen tarvitaan liikevara, joka kattaa palkin taipuman lasiseinän asennuksen jälkeen: w_S + viruma ≈ 8 mm → **liikevara ≥ 15 mm** (karmin yläpää liukuvaksi, tiivistys joustavalla nauhalla). Ovikiskon on sallittava sama liike.

## 5 Reunapalkit 48x123 C24

Palkki on yhtenäinen x 5700…9872, tuet pilareilla; alkupää (x 5700) ei ole pystysuunnassa tuettu (nurkkalevy siirtää vain vaakavoimia). Vasa x = 5674 tukeutuu hirsien päihin.

**Takareuna**, pilarijako 965:

- takareunapalkki, taivutus: 10.1 / 14.3 MPa = **70 %** OK (M_Ed = 1.22 kNm)
- takareunapalkki, leikkaus: 1.56 / 2.29 MPa = **68 %** OK (V_Ed = 4.12 kN)
- takareunapalkki, tukipaine pilarin päällä: 0.88 / 1.43 MPa = **61 %** OK (R = 6.1 kN)
- takareunapalkki, taipuma w_fin: 0.41 / 3.22 mm = **13 %** OK (raja L/300)
- takareunapalkki, lumen taipuma lasituksen/oven yläpuolella: 0.31 / 1.93 mm = **16 %** OK (raja min(L/500; 5 mm))

**Etureuna**, pilarijako 1372:

- etureunapalkki, taivutus: 10.1 / 14.3 MPa = **70 %** OK (M_Ed = 1.22 kNm)
- etureunapalkki, leikkaus: 1.72 / 2.29 MPa = **75 %** OK (V_Ed = 4.54 kN)
- etureunapalkki, tukipaine pilarin päällä: 1.02 / 1.43 MPa = **71 %** OK (R = 7.1 kN)
- etureunapalkki, taipuma w_fin: 1.65 / 4.58 mm = **36 %** OK (raja L/300)

## 6 Pilarit liimapuu GL30c 115x115

Pilarit nivelelliset molemmista päistä, nurjahduspituus = pilarin pituus (alapää -100, yläpää palkin alapinta). Yläpää tuettu kattolevyn ja tuulisiteiden kautta. Tuuli pilariin lasituksen/seinän kuormitusleveydeltä. Yhdistelyt: (a) 1,15G + 1,5S + 1,5·0,6W (keski­pitkä kmod 0,8 varmalla puolella), (b) 1,15G + 1,5·0,7S + 1,5W (lyhyt, kmod 0,9).

| pilari | L mm | λ_rel | k_c | N_Ed kN (a) | tuulen lev. mm | M_Ed kNm | käyttöaste | nosto N_Ed kN |
|---|---|---|---|---|---|---|---|---|
| takareuna x 6362 | 2108 | 0.96 | 0.80 | 3.8 | 965 | 0.53 | 10 % | 1.3 |
| takareuna x 7328 | 2108 | 0.96 | 0.80 | 5.0 | 965 | 0.53 | 10 % | 1.6 |
| takareuna x 8292 | 2108 | 0.96 | 0.80 | 4.8 | 965 | 0.53 | 10 % | 1.0 |
| takareuna x 9258 | 2108 | 0.96 | 0.80 | 6.1 | 1492 | 0.81 | 15 % | 2.2 |
| etureuna x 6512 | 2108 | 0.96 | 0.80 | 5.6 | 209 | 0.11 | 4 % | 1.9 |
| etureuna x 7885 | 2108 | 0.96 | 0.80 | 7.1 | 209 | 0.11 | 5 % | 1.9 |
| etureuna x 9258 | 2108 | 0.96 | 0.80 | 6.4 | 209 | 0.11 | 5 % | 2.3 |
| pääty y 1046 (välipalkki) | 2442 | 1.12 | 0.67 | 11.4 | 527 | 0.39 | 12 % | 2.1 |
| pääty y 2100 (harjapalkki) | 2879 | 1.31 | 0.52 | 8.8 | 1054 | 1.07 | 22 % | 2.1 |
| pääty y 3154 (välipalkki) | 2442 | 1.12 | 0.67 | 11.4 | 1054 | 0.77 | 17 % | 2.1 |

Suurin käyttöaste 22 %. Nostovoima pilarin yläpäässä (0,9G – 1,5W), ilman jäykistyksen lisävoimia; ks. kohta 8.

## 6b Lasiseinän karmitolpat 90x90 GL30c (VE2)

Kantamaton karmitolppa, jänne lattiasta välipalkin alapintaan L = 2314, kuormitusleveys 1245 mm.

- karmitolppa, taivutus tuulesta: 6.74 / 24.8 MPa = **27 %** OK (M_Ed = 0.82 kNm)
- karmitolppa, taipuma tuulesta: 4.29 / 7.71 mm = **56 %** OK (raja L/300, lasivalmistajan raja tarkistetaan)

## 6c Päädyn liukuovien ylätuki 48x98 C24

Päätypilarit on siirretty 150 mm sisemmäs lattian reunasta, jotta liukuovet ja niiden alakisko mahtuvat lattialle pilarien ulkopuolelle. Ylätuki on pilarien ulkopinnassa reunapalkkien tasolla (alapinta +2.008) ja kantaa yläkiskon sekä tuulen ovien yläosasta ja kiinteästä lasista (kuormitusleveys 1.19 m), jänne pilarien välissä 939. Ovilehtien paino alakiskolle (lattia). Ylätuki jatkuu myös etummaiseen (avoimeen) väliin ja toimii **umpilaudoitetun päätykolmion** alajuoksuna (muutettu 11.12.2026, ennen kiinteä lasi). Kolmion runko 48x98 C24 k600 lappeellaan pilarien ulkopinnan tasossa (tolppien jänne enintään 868 mm, tuulen taivutusjännitys 1.5 MPa), vaakasuorat naulausrimat 22x100 k600 (alin ylätuen kyljessä) ja peiterimalaudoitus; ei vaneria (tilaajan valinta 11.12.). Kolmion paino (n. 0,25 kN/m²) on ylätuelle ja pilareille merkityksetön.

- päädyn ylätuki, taivutus tuulesta: 3.42 / 19.4 MPa = **18 %** OK (M_Ed = 0.13 kNm)
- päädyn ylätuki, taipuma tuulesta (yläkisko): 0.79 / 1.88 mm = **42 %** OK (raja min(L/500; 3 mm))

## 7 Jäykistys

Tuulikuorma katon tasoon (seinien yläpään osuus + katon pystyprojektio), c_f ≈ 0,85·(0,8 + 0,5):

- Tuuli etusivulle (y-suunta): A = 9.9 m² → F_y,k = 6.5 kN. Kattolevy (tuulisiteet) jakaa puolet hirsipäätyyn J (1. vasan välikappaleet ja kannakkeet) ja puolet päädyn vetotangoille.
- Tuuli päätyyn (x-suunta): A = 7.1 m² → F_x,k = 4.6 kN. Siirtyy palkkien kautta hirsipäätyyn J (kannakkeet veto/puristus) ja takaseinän levyjäykistykseen.

Tuulisiteet 40x2 (S250GD, reikärivi 3 x ø5): kattolevyn tukireaktio päädyssä H_Ed = 4.9 kN, jakautuu kahdelle lappeelle; sidekentän diagonaalin kulma sin θ = 0.79.

- tuulisiteen veto: 3.11 / 13.0 kN = **24 %** OK
  - Siteen pään kiinnitys: 4 ankkurinaulaa 4,0x40 (F_v,Rd = 0.80 kN/naula), vähintään 4.

Päädyn vetotangot ø12 (M12, lujuus 4.6, A_s = 84,3 mm²) kahdessa uloimmassa välissä: H = 2.4 kN per väli, väli 939 x 2006 mm.

- vetotangon veto: 5.78 / 24.3 kN = **24 %** OK
  - Vetotangon pystykomponentti pilarin alapäähän: nosto/puristus ±5.2 kN (lisätään pilarin ankkurointiin ja perustukseen).
**Päätykolmion vaikutus jäykistykseen** (peiterimalaudoitus rimoilla, ei vaneria, muutettu 11.12.): kolmio on ylätuen yläpuolella (+2.106 → vasojen alapinta), eli pilarien yläpäiden ja kattotason välissä. Päädyn vaakavoima tulee kattotasosta pilarien yläpäihin ja siirtyy perustukselle pilarien välissä, ylätuen alapuolella – siellä ovat liukuovet, joten **vetotangot tarvitaan edelleen**. Vanerilla jäykistetty kolmio sitoisi pilarien ja palkkien päät levyksi, mutta senkin kehävaikutus olisi vain n. 303 N/mm eli 12 % vetotankojen jäykkyydestä (2539 N/mm). Siksi vaneri jätetään pois: pelkkä laudoitus rimoilla ei ole jäykistävä levy, eikä kolmiota lasketa jäykistykseen. Rungon tolpat ja ylätuki sitovat kuitenkin sisempien pilarien yläpäät sivusuunnassa ylätuen yläpuolelta, ja kolmio poistaa lasin liikevaraongelman päädyn yläosasta. x-suuntaiseen jäykistykseen (takaseinä, kannakkeet) kolmio ei vaikuta.


Takaseinä (rankarunko 48x98 k600 + havuvaneri 12 mm), pituus 3.73 m, naulaus 2,8x50 k100 levyn reunoilla (F_f,Rd ≈ 0.48 kN/naula, EN 1995-1-1 9.2.4.2 menetelmä A):

- takaseinän levyjäykistys: 6.96 / 18.1 kN = **38 %** OK (koko x-suuntainen tuuli takaseinälle)
  - Seinän päätytolpan ankkurointi (nosto): 3.9 kN.
- Hirsipäädyn kannakkeet: x-suuntainen tuuli (puolet kattotasoon, jaettuna 3 kannakkeelle) N_Ed = ±1.2 kN / kannake; y-suuntainen tuuli 1. vasan välikappaleille ja kannakkeille yhteensä 4.9 kN.

## 8 Liitokset

**K1 Väli- ja harjapalkin teräskannake hirsipäätyyn J** (detalji 5.1–5.2). **4 x M16 8.8** hirren läpi kahteen hirsikerrokseen, taustalevy 200x310x10, aluslevyt 60x60x6 hirren sisäpinnassa. Leikkaus: paksu teräslevy, kuorma kohtisuoraan syitä vastaan: f_h,90,k = 13.9 MPa (ρ_k = 320, t = 150 mm), M_y,Rk = 324 Nm → F_v,Rd = 10.3 kN/pultti. Hyllyn kuorma 65 mm seinästä aiheuttaa momentin, jonka ylempi pulttipari ottaa vetona (rivit 250 ja 60 mm levyn alareunasta, puristus levyn alareunassa) + aksiaalivoima ±1.2 kN / 4: F_ax,Ed = 1.24 kN/pultti; aluslevyn puristus hirteen F_ax,Rd = 3·f_c,90,d·A = 13.6 kN (f_c,90,k 2,2 MPa, oletus).

- kannake, pultit hirteen: 4 x M16, leikkaus 1.9 kN + veto 1.24 kN / pultti: 0.04 / 1.00  = **4 %** OK ((F_ax/R_ax)² + (F_v/R_v)²)
- kannake, palkin 2 x M12 (sivulevyt 6, kaksileikkeinen): 1.78 / 26.2 kN = **7 %** OK (nosto 1.4 + aksiaali 1.2 kN, f_h,90)
  - M12-pultit palkissa: etäisyys palkin päästä ≥ 84 mm (kuormitettu pää, aksiaalivoima seinää kohti) ja palkin alareunasta ≥ 4d = 48 mm → sivulevyt 130x150x6, pultit 90 mm palkin päästä, 50 ja 115 mm alapinnasta.
- kannake, sivulevyjen hitsit taustalevyyn (a4, 4 x 150): 7.79 / 241 MPa = **3 %** OK (S355, f_vw,d)
  - Pultit eri hirsikerroksiin, reunaetäisyys hirren yläpinnasta ≥ 4d = 64 mm, väli ≥ 4d. **Edellyttää, että kannakkeen kohdalla on hirttä** (ei kevytrakenteista päätykolmiota) – tarkistetaan.

**K2 Vasa – palkki, kattotuoliankkuri jokaisessa risteyksessä** (detalji 6.1–6.2). Ankkurinaula 4,0x40 teräslevyn läpi (ohut levy): F_v,Rk ≈ 1,15 kN → F_v,Rd = 0.80 kN (tuuli, kmod 0,9). Ankkurissa 4 naulaa vasaan ja 4 palkkiin; mitoittaa toisen puolen naulat. Nostovoima (0,9G – 1,5W) suurimmalla kuormitusleveydellä:

| tuki | nosto F_Ed kN | kapasiteetti kN | KA |
|---|---|---|---|
| reunapalkki | 1.43 | 3.18 | 45 % |
| välipalkki | 0.82 | 3.18 | 26 % |
| harjapalkki | 0.40 | 3.18 | 13 % |

- kattotuoliankkuri, 4 + 4 ankkurinaulaa 4,0x40: 1.43 / 3.18 kN = **45 %** OK (tuotteen ilmoittama nostokestävyys oltava ≥ F_Ed)

**K3 Palkki – pilari ja K4 pilari – anturapalkki.** Mitoittavat voimat (vetotankojen pystykomponentti vaikuttaa vain pilarin alapäähän, koska tangon yläpää on kiinni pilarissa):

| pilari | puristus N_Ed kN | nosto yläpäässä kN (katto) | nosto alapäässä kN (sis. vetotangot) |
|---|---|---|---|
| takareuna x 6362 | 3.8 | 1.3 | 1.3 |
| takareuna x 7328 | 5.0 | 1.6 | 1.6 |
| takareuna x 8292 | 4.8 | 1.0 | 1.0 |
| takareuna x 9258 | 6.1 | 2.2 | 7.4 |
| etureuna x 6512 | 5.6 | 1.9 | 1.9 |
| etureuna x 7885 | 7.1 | 1.9 | 1.9 |
| etureuna x 9258 | 6.4 | 2.3 | 7.5 |
| pääty y 1046 (välipalkki) | 11.4 | 2.1 | 7.3 |
| pääty y 2100 (harjapalkki) | 8.8 | 2.1 | 2.1 |
| pääty y 3154 (välipalkki) | 11.4 | 2.1 | 7.3 |

Pilarihattu (detalji 5.3): pohjalevy 130x130x8, sivulevyt 6 mm palkin ja pilarin sivuilla, 2 x M12 8.8 palkin ja 2 x M12 8.8 pilarin läpi; reunapalkin pilarilla (6.1) 1 x M10 reunapalkin ja 2 x M12 pilarin läpi.

- pilarihattu, pilarin pään puristus (syiden suuntaan): 0.86 / 16.3 MPa = **5 %** OK
- pilarihattu, palkin tukipaine pohjalevyllä: 0.67 / 2.92 MPa = **23 %** OK (l_ef = 190, k_c,90 = 1,75)
- pilarihattu, nosto: 2 x M12 palkin ja 2 x M12 pilarin läpi: 2.11 / 26.2 kN = **8 %** OK (pilarin pultit ≥ 84 mm pilarin yläpäästä)
- reunapalkin pilarihattu, nosto: 1 x M10 reunapalkin läpi: 2.29 / 5.72 kN = **40 %** OK

**K4 Pilarikenkä anturapalkkiin** (detalji 6.3–6.4): pohjalevy 160x100x10, **2 x M12 kemiallinen ankkuri** h_ef ≥ 110, väli 110 palkin suuntaisesti. Mitoittaa takalinjan kulmapilari: nosto 7.5 kN (sis. vetotangot), vaakavoima ≤ 2 kN, reunaetäisyydet c₁ = 57 (varren ulkopinta) ja c₂ = 55 (varren pää). Yksinkertaistettu EN 1992-4, halkeillut betoni C25/30, γ_M = 1,5; sidoslujuus τ_Rk,cr = 7.0 MPa on **oletus** – tarkistetaan valitun ankkurin arvoilla tai valmistajan ohjelmalla (reunaetäisyys on pieni; vaihtoehto valuun asennettavat kierretangot). Halkeaminen: varressa raudoitus.

- pilarikenkä, ankkurit: betonin kartiomurto (veto): 7.52 / 15.8 kN = **48 %** OK (A_c,N/A⁰ = 0.67, ψ_s = 0.80)
- pilarikenkä, ankkurit: sidosmurto (veto): 7.52 / 11.2 kN = **67 %** OK
- pilarikenkä, ankkurit: reunamurto (leikkaus kohti reunaa c₁): 2.00 / 6.36 kN = **31 %** OK
- pilarikenkä, ankkurit: veto + leikkaus: 0.72 / 1.00  = **72 %** OK (β_N^1,5 + β_V^1,5)
- pilarikenkä, pilarin 2 x M12 keskilevyn läpi (nosto): 7.52 / 31.2 kN = **24 %** OK (pultit ≥ 84 mm pilarin alapäästä, väli ≥ 5d = 60)

- vetotangon pää, levy pilariin 2 x M12 8.8 läpipultti: 5.78 / 13.1 kN = **44 %** OK (yksileikkeinen, ohut levy, f_h,90 (varmalla puolella))
  - Alapään levyssä alempi pultti ≥ 84 mm pilarin alapäästä (kuormitettu pää). Aiempi 2 x ruuvi 10x100 ei riittänyt (n. 140 %).

- päädyn ylätuki, kiinnitys pilariin 2 x ruuvi 8x160 (tuulen imu): 1.10 / 5.82 kN = **19 %** OK (ulosveto / kannan läpivetäytyminen (kanta 20))

- 1. vasan välikappale hirteen, kulmalevy 2 x ruuvi 8x120: 2.45 / 3.77 kN = **65 %** OK (koko y-voima välikappaleille (varmalla puolella), d_ef = 6)

**K5 Lattian pituuspalkit laatan reunaan**: ks. kohta 9 (tukireaktio lasketaan lattian yhteydessä).

## 9 Lattia

Kansilauta jatkuvana poikkipalkkien yli, pistekuorma Q_k = 2.0 kN (50x50) yhdelle laudalle (SC3, keskipitkä, k_sys = 1). Hyötykuorman tasainen osa ei mitoita.

- kansilauta 28x120, poikkipalkit k500 (valittu, poikkeama – ks. selostus): 19.6 / 14.5 MPa = **135 %** **EI RIITÄ** (M_Ed = 0.307 kNm)

Vaihtoehdot:

| kansilauta | poikkipalkit | käyttöaste | tila | huom. |
|---|---|---|---|---|
| 28x120 | k500 | 135 % | ei riitä |  |
| 28x120 | k400 | 108 % | ei riitä |  |
| 28x120 | k350 | 94 % | OK |  |
| 28x145 | k400 | 89 % | OK |  |
| 28x145 | k500 | 112 % | ei riitä |  |
| 34x120 | k500 | 92 % | OK | lattia +6 mm |

Poikkipalkit 48x123 kyll. k500, jänne 1006 (pituuspalkkien suurin väli 1054):

- poikkipalkki, taivutus: 6.41 / 11.6 MPa = **55 %** OK (M_Ed = 0.78 kNm (q tai Q))
- poikkipalkki, taipuma (ominais, välitön): 0.23 / 2.51 mm = **9 %** OK (raja L/400)

Pituuspalkit 48x123 kyll. (yksinkertainen, muutettu 12.12.2026 – ennen 2x48x123), suurin kuormitusleveys 1054 mm. Tukilinjat: terassin kohdalla laatan pääty x 6305 + anturat x 7328, 8292, 9258; sen takana seinälinja J x 5465 + anturat x 6362, 7328, 8292, 9258.

- pituuspalkki, taivutus: 7.35 / 11.6 MPa = **63 %** OK (M_Ed = 0.89 kNm)
- pituuspalkki, leikkaus: 1.52 / 1.86 MPa = **82 %** OK (V_Ed = 4.0 kN, k_cr = 0,67)
- pituuspalkki, tukipaine teräsjalan U-kengällä (48 x 100): 0.94 / 1.74 MPa = **54 %** OK (l_ef = 100 + 2 x 30, k_c,90 = 1,5)
- pituuspalkki, taipuma (ominais, välitön): 0.74 / 3.43 mm = **21 %** OK (raja L/400, L = 1372)
- Pituuspalkin tukireaktio: välianturat 5.2 kN, laatan reunaan (K5) 2.0 kN, VE2 etureunan pilarianturat 7.2 kN.
- **K5 pituuspalkki laatan reunaan** (detalji 7.1): kulmateräs L100x100x8, pituus 120, 2 x betoniruuvi ø10 h_ef ≥ 60 laatan reunaan, 4 x ruuvi 6x60 palkkiin (sijainti; kuorma hyllyn tukipaineella). R_Ed = 1.95 kN, epäkeskisyys 56 mm → veto 0.91 kN ja leikkaus 0.98 kN / ruuvi. Betoniruuvin mitoitusarvot N_Rd 3.0 kN / V_Rd 4.0 kN ovat **oletus** (tyypillinen tuote, halkeillut C20/25) – tarkistetaan valitun tuotteen arvoilla ja laatan reunan kunto; ruuvin etäisyys laatan alapintaan ≥ 90 mm.
- pituuspalkin kulmateräs laattaan, betoniruuvi veto + leikkaus: 0.55 / 1.00  = **55 %** OK (lineaarinen yhteisvaikutus)
- kulmateräs L100x100x8, hyllyn taivutus: 73.2 / 235 MPa = **31 %** OK

## 10 Perustukset

Kesäkeittiön pohja on valmis routaeristetty sorapatja: sora, XPS 100 mm (Finnfoam), murske 0/32 150 mm, murskepinta ≈ -0.220. Syviä anturoita ei tehdä eikä eristettä rikota. Pilarit tukeutuvat yhtenäiseen teräsbetoniseen **T-anturapalkkiin** (U-muoto: etu-, pääty- ja takalinja): **jalka 600 x 100** suoraan eristeen päällä (murske poistetaan jalan kohdalta, muovikalvo väliin) ja jalan päällä **varsi 220 x 140** (yläpinta −0,130). Jalka on keskeisesti pilarilinjan alla ja peittyy 50 mm murskeella; näkyvä varsi on lattian reunan sisäpuolella (takalinjalla takaseinän ulkopinnan tasossa), joten perustus ei tule lattian reunan yli. Palkki jakaa kuorman eristeelle ja sen paino vastustaa tuulen nostoa; päädyn vetotankojen pystyvoimat kumoutuvat päätypalkissa. Etu- ja takalinjan pituuspalkit lepäävät varren päällä, muut pituuspalkit säädettävillä teräsjaloilla upotettujen harkkojen päällä. Yksittäiset matalat anturat eivät painollaan riittäisi nostoon (enintään 7.5 kN / pilari).

Palkin paino 2.18 kN/m. Linjat (kulmapilarit päätylinjassa, pituudet jalan mukaan):

| linja | pituus m | pilareita | N_Ed kN (sis. palkki, lattia) | keskim. pohjapaine kPa | nosto kN (katto) | 0,9 × paino kN |
|---|---|---|---|---|---|---|
| etulinja | 3.24 | 2 | 34.8 | 18 | 3.9 | 6.4 |
| takalinja | 4.08 | 3 | 41.4 | 17 | 4.0 | 8.0 |
| päätylinja | 4.82 | 5 | 71.7 | 25 | 10.8 | 9.4 |

- anturapalkki, paikallinen pohjapaine eristeelle (L = 1.0 m pilarin alla): 31.8 / 90.0 kPa = **35 %** OK (XPS σ_Rd = 90 kPa (oletus))
- anturapalkki, nosto koko U-palkille (0,9 × paino): 18.6 / 23.8 kN = **78 %** OK (katon nosto; vetotankojen voimat kumoutuvat palkissa)
- anturapalkki, paikallinen nosto (paino 2.0 m matkalta): 2.29 / 3.92 kN = **58 %** OK
- anturapalkki, pituussuuntainen taivutus (2 T12 varren yläosassa ja jalassa): 4.76 / 16.8 kNm = **28 %** OK (vetotankojen voimapari ±5.2 kN välillä 1054)
- anturapalkin jalka, poikittainen taivutus (uloke 328 mm, T10 k200): 1.70 / 9.27 kNm/m = **18 %** OK (takalinja, varsi ulkoreunassa)
  - Raudoitus: varren yläosassa 2 T12, jalan alapinnassa 2 T12 pituussuuntaan ja T10 k200 poikittain, hakaset T8 k300 varresta jalkaan; kulmissa ja jatkoksissa limitys 600; betoni C25/30, peite 35. Pilarikengät kemiallisin ankkurein M12 (takalinjalla ankkurit palkin suuntaisesti, reunaetäisyys ≥ 55 mm, tai valuun asennettavat kierretangot). Etulinjan pää 10 mm irti terassilaatan päädystä; 1. etupilari 150 mm sisempänä, jotta ankkureille jää reunaetäisyyttä palkin päähän.

**Lattian anturaharkot 400 x 400 x 100** upotettuina suoraan eristeen päälle (murske poistetaan harkon kohdalta, 50 mm murskeen alla, eivät näy), päällä säädettävä teräsjalka pituuspalkkiin:

- lattian harkko, puristus eristeelle: 35.1 / 90.0 kPa = **39 %** OK (N_Ed = 5.6 kN)

Sorapatja ja routaeriste ulottuvat tilaajan tiedon mukaan riittävän kauas rakennuksesta (26.11.2026), joten kaikki anturapalkit ja harkot, myös saunan edustan etulattian harkot, ovat routasuojatulla alueella.

## 11 Yhteenveto

| tunnus | kohde | käyttöaste | tila |
|---|---|---|---|
| V1 | vasa, taivutus | 46 % | OK |
| V2 | vasa, leikkaus | 41 % | OK |
| V3 | vasa, taivutus nostossa (tuuli, SC2 lyhyt) | 18 % | OK |
| V4 | vasa, taipuma w_fin, kenttä | 19 % | OK |
| V4 | vasa, taipuma w_fin, räystäsuloke | 85 % | OK |
| P1 | välipalkki, taivutus (yläreuna tuettu vasoilla k900, k_crit = 1) | 46 % | OK |
| P2 | välipalkki, leikkaus | 44 % | OK |
| P3 | välipalkki, nosto, alareuna tukematon (λ_rel,m = 0.61, k_crit = 1.00) | 7 % | OK |
| P4 | välipalkki, tukipaine pilarin päällä (l_ef = 115+30) | 52 % | OK |
| P5 | välipalkki, tukipaine kannakkeen hyllyllä (hylly 100 mm) | 40 % | OK |
| P6 | välipalkki, taipuma w_fin | 67 % | OK |
| P1 | harjapalkki, taivutus (yläreuna tuettu vasoilla k900, k_crit = 1) | 36 % | OK |
| P2 | harjapalkki, leikkaus | 34 % | OK |
| P3 | harjapalkki, nosto, alareuna tukematon (λ_rel,m = 0.61, k_crit = 1.00) | 7 % | OK |
| P4 | harjapalkki, tukipaine pilarin päällä (l_ef = 115+30) | 40 % | OK |
| P5 | harjapalkki, tukipaine kannakkeen hyllyllä (hylly 100 mm) | 31 % | OK |
| P6 | harjapalkki, taipuma w_fin | 52 % | OK |
| R1 | takareunapalkki, taivutus | 70 % | OK |
| R2 | takareunapalkki, leikkaus | 68 % | OK |
| R3 | takareunapalkki, tukipaine pilarin päällä | 61 % | OK |
| R4 | takareunapalkki, taipuma w_fin | 13 % | OK |
| R5 | takareunapalkki, lumen taipuma lasituksen/oven yläpuolella | 16 % | OK |
| R1 | etureunapalkki, taivutus | 70 % | OK |
| R2 | etureunapalkki, leikkaus | 75 % | OK |
| R3 | etureunapalkki, tukipaine pilarin päällä | 71 % | OK |
| R4 | etureunapalkki, taipuma w_fin | 36 % | OK |
| C1 | pilari takareuna x 6362, puristus + taivutus | 10 % | OK |
| C1 | pilari takareuna x 7328, puristus + taivutus | 10 % | OK |
| C1 | pilari takareuna x 8292, puristus + taivutus | 10 % | OK |
| C1 | pilari takareuna x 9258, puristus + taivutus | 15 % | OK |
| C1 | pilari etureuna x 6512, puristus + taivutus | 4 % | OK |
| C1 | pilari etureuna x 7885, puristus + taivutus | 5 % | OK |
| C1 | pilari etureuna x 9258, puristus + taivutus | 5 % | OK |
| C1 | pilari pääty y 1046 (välipalkki), puristus + taivutus | 12 % | OK |
| C1 | pilari pääty y 2100 (harjapalkki), puristus + taivutus | 22 % | OK |
| C1 | pilari pääty y 3154 (välipalkki), puristus + taivutus | 17 % | OK |
| L1 | karmitolppa, taivutus tuulesta | 27 % | OK |
| L2 | karmitolppa, taipuma tuulesta | 56 % | OK |
| H1 | päädyn ylätuki, taivutus tuulesta | 18 % | OK |
| H2 | päädyn ylätuki, taipuma tuulesta (yläkisko) | 42 % | OK |
| J1 | tuulisiteen veto | 24 % | OK |
| J2 | vetotangon veto | 24 % | OK |
| J3 | takaseinän levyjäykistys | 38 % | OK |
| K1 | kannake, pultit hirteen: 4 x M16, leikkaus 1.9 kN + veto 1.24 kN / pultti | 4 % | OK |
| K1b | kannake, palkin 2 x M12 (sivulevyt 6, kaksileikkeinen) | 7 % | OK |
| K1c | kannake, sivulevyjen hitsit taustalevyyn (a4, 4 x 150) | 3 % | OK |
| K2 | kattotuoliankkuri, 4 + 4 ankkurinaulaa 4,0x40 | 45 % | OK |
| K3a | pilarihattu, pilarin pään puristus (syiden suuntaan) | 5 % | OK |
| K3b | pilarihattu, palkin tukipaine pohjalevyllä | 23 % | OK |
| K3c | pilarihattu, nosto: 2 x M12 palkin ja 2 x M12 pilarin läpi | 8 % | OK |
| K3d | reunapalkin pilarihattu, nosto: 1 x M10 reunapalkin läpi | 40 % | OK |
| K4a | pilarikenkä, ankkurit: betonin kartiomurto (veto) | 48 % | OK |
| K4b | pilarikenkä, ankkurit: sidosmurto (veto) | 67 % | OK |
| K4c | pilarikenkä, ankkurit: reunamurto (leikkaus kohti reunaa c₁) | 31 % | OK |
| K4d | pilarikenkä, ankkurit: veto + leikkaus | 72 % | OK |
| K4e | pilarikenkä, pilarin 2 x M12 keskilevyn läpi (nosto) | 24 % | OK |
| T1 | vetotangon pää, levy pilariin 2 x M12 8.8 läpipultti | 44 % | OK |
| H3 | päädyn ylätuki, kiinnitys pilariin 2 x ruuvi 8x160 (tuulen imu) | 19 % | OK |
| J4 | 1. vasan välikappale hirteen, kulmalevy 2 x ruuvi 8x120 | 65 % | OK |
| L3 | kansilauta 28x120, poikkipalkit k500 (valittu, poikkeama – ks. selostus) | 135 % | poikkeama |
| L5 | poikkipalkki, taivutus | 55 % | OK |
| L6 | poikkipalkki, taipuma (ominais, välitön) | 9 % | OK |
| L7 | pituuspalkki, taivutus | 63 % | OK |
| L9 | pituuspalkki, leikkaus | 82 % | OK |
| L10 | pituuspalkki, tukipaine teräsjalan U-kengällä (48 x 100) | 54 % | OK |
| L8 | pituuspalkki, taipuma (ominais, välitön) | 21 % | OK |
| K5 | pituuspalkin kulmateräs laattaan, betoniruuvi veto + leikkaus | 55 % | OK |
| K5b | kulmateräs L100x100x8, hyllyn taivutus | 31 % | OK |
| F1 | anturapalkki, paikallinen pohjapaine eristeelle (L = 1.0 m pilarin alla) | 35 % | OK |
| F2 | anturapalkki, nosto koko U-palkille (0,9 × paino) | 78 % | OK |
| F3 | anturapalkki, paikallinen nosto (paino 2.0 m matkalta) | 58 % | OK |
| F4 | anturapalkki, pituussuuntainen taivutus (2 T12 varren yläosassa ja jalassa) | 28 % | OK |
| F6 | anturapalkin jalka, poikittainen taivutus (uloke 328 mm, T10 k200) | 18 % | OK |
| F5 | lattian harkko, puristus eristeelle | 39 % | OK |

