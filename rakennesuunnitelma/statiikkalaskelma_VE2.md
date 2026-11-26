# Statiikkalaskelma – kesäkeittiö VE2 (luonnos)

Laadittu 24.11.2026 skriptillä `skriptit/statiikka.py`. Laskelma perustuu eurokoodeihin (SFS-EN 1990, 1991-1-1/-3/-4, 1995-1-1, 1993-1-1/-8, 1997-1) ja Suomen kansallisiin liitteisiin. **Lähtötiedoissa on oletuksia** (ks. rakenneselostus), joten laskelma on luonnos, joka tarkistetaan ja hyväksytetään pätevällä rakennesuunnittelijalla.

Vaihtoehto VE2: lasiseinä välipalkin alla (y 1046), edessä avoin katos, etureunassa 3 pilaria (jako 1524). VE2A ja VE2B ovat rakenteellisesti samat.

## 1 Kuormat

- Seuraamusluokka CC1, K_FI = 1.0. Murtorajatila: max(1,35·K_FI·G ; K_FI·(1,15·G + 1,5·Q)), nosto 0,9·G – 1,5·W. ψ0 lumi 0.7, ψ2 lumi 0.2, ψ0 tuuli 0.6.
- Lumi: s_k = 2.75 kN/m², μ1 = 0,8 (α = 22,5°), C_e = C_t = 1 → **s = 2.20 kN/m²** vaakaprojektiota kohti. Lumen kinostuminen keittiökaton ja päärakennuksen katon liitoksessa jätetty huomiotta (tasoero ≈ 0,17 m, lappeet samansuuntaiset; lumi ei liu'u päärakennuksen katolta keittiökatolle).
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
| rima 25x50 pystyssä | 10417 | 17.1 | 666 |
| lauta 22x100 lappeellaan | 8067 | 17.8 | 538 |
| rima 32x50 pystyssä | 13333 | 17.1 | 853 |
| 48x48 | 18432 | 17.2 | 1188 |

## 3 Vasat 48x98 C24 k900

Vasa on jatkuva räystäältä harjalle: tuet reunapalkki y = -8, välipalkki y = 1046, harjapalkki y = 2100; räystäsuloke 592 mm (vaakaprojektio). Lasketaan vaakaprojektiolla (pystykuormien momentit samat); taipuma kohtisuoraan lapetta EI·cos²α.

Kuorma: γG·g = 0.28 kN/m, γQ·s = 2.97 kN/m (kenttäkuormitus kaikilla yhdistelmillä).

- vasa, taivutus: 7.43 / 14.9 MPa = **50 %** OK (M_Ed = 0.57 kNm)
- vasa, leikkaus: 1.03 / 2.29 MPa = **45 %** OK (V_Ed = 2.16 kN)
- vasa, taivutus nostossa (tuuli, SC2 lyhyt): 3.10 / 16.8 MPa = **18 %** OK (M_Ed = 0.24 kNm)
- vasa, taipuma w_fin, kenttä: 0.77 / 3.80 mm = **20 %** OK (raja L/300 (ulokkeella 2L/300))
- vasa, taipuma w_fin, räystäsuloke: 3.96 / 4.28 mm = **93 %** OK (raja L/300 (ulokkeella 2L/300))

Vasojen tukireaktiot metriä kohti (kN/m), joista palkkien pistekuormat = reaktio × vasan kuormitusleveys:

| tuki | G | S (max kenttäkuormitus) | W nosto (ylös) |
|---|---|---|---|
| reunapalkki | 0.32 | 2.78 | 1.14 |
| välipalkki | 0.29 | 2.90 | 0.67 |
| harjapalkki (yksi lape) | 0.12 | 1.11 | 0.33 |


## 4 Väli- ja harjapalkit GL30c 90x225

Tuet: teräskannake hirsipäädyssä x = 5515 ja päätypilari x = 9407.5 (jänne 3892), uloke päätyräystääseen 510. Kuormat vasoilta pistekuormina (x: kuormitusleveys): 5674: 358, 6341: 784, 7241: 900, 8141: 900, 9041: 900, 9941: 474.

**Välipalkki** (vasoilta yhdeltä lappeelta: g = 0.29 kN/m, s = 2.90 kN/m kuormitusleveydelle):

- välipalkki, taivutus (yläreuna tuettu vasoilla k900, k_crit = 1): 12.0 / 22.0 MPa = **54 %** OK (M_Ed = 9.10 kNm)
- välipalkki, leikkaus: 1.09 / 2.33 MPa = **47 %** OK (V_Ed = 9.89 kN)
- välipalkki, nosto, alareuna tukematon (λ_rel,m = 0.62, k_crit = 1.00): 1.93 / 24.8 MPa = **8 %** OK (M_Ed = 1.47 kNm)
- välipalkki, tukipaine pilarin päällä (l_ef = 115+30): 0.93 / 1.67 MPa = **56 %** OK (R = 12.2 kN)
- välipalkki, tukipaine kannakkeen hyllyllä (hylly 100 mm): 0.75 / 1.67 MPa = **45 %** OK (R = 8.8 kN)
- välipalkki, taipuma w_fin: 10.7 / 13.0 mm = **82 %** OK (w_inst,G = 1.0, w_inst,S = 7.7 mm, raja L/300)

**Harjapalkki** (vasoilta molemmilta lappeilta: g = 0.24 kN/m, s = 2.21 kN/m kuormitusleveydelle):

- harjapalkki, taivutus (yläreuna tuettu vasoilla k900, k_crit = 1): 9.26 / 22.0 MPa = **42 %** OK (M_Ed = 7.03 kNm)
- harjapalkki, leikkaus: 0.84 / 2.33 MPa = **36 %** OK (V_Ed = 7.64 kN)
- harjapalkki, nosto, alareuna tukematon (λ_rel,m = 0.62, k_crit = 1.00): 1.91 / 24.8 MPa = **8 %** OK (M_Ed = 1.45 kNm)
- harjapalkki, tukipaine pilarin päällä (l_ef = 115+30): 0.72 / 1.67 MPa = **43 %** OK (R = 9.4 kN)
- harjapalkki, tukipaine kannakkeen hyllyllä (hylly 100 mm): 0.58 / 1.67 MPa = **35 %** OK (R = 6.8 kN)
- harjapalkki, taipuma w_fin: 8.33 / 13.0 mm = **64 %** OK (w_inst,G = 0.8, w_inst,S = 5.9 mm, raja L/300)

**Palkkivaihtoehdot** (sama laskenta, suurin käyttöaste väli-/harjapalkista; yläpinnan korko pysyy, korkeampi palkki laskee alapintaa):

| palkki | taivutus KA | taipuma KA | välipalkin liike w_fin–w_G mm | alapinta alempana mm | tila |
|---|---|---|---|---|---|
| 2x48x198 C24 (alkup. luonnos) | 106 % | 133 % | 16 | 0 | ei riitä |
| 2x48x223 C24 | 84 % | 94 % | 11 | 25 | OK |
| 3x48x198 C24 | 71 % | 91 % | 11 | 0 | OK |
| GL30c 90x225 (valittu) | 54 % | 82 % | 10 | 27 | OK |
| GL30c 115x225 | 43 % | 65 % | 8 | 27 | OK |

VE2: lasiseinä on välipalkin alla. Lasiseinän yläliitokseen tarvitaan liikevara, joka kattaa palkin taipuman lasiseinän asennuksen jälkeen: w_S + viruma ≈ 10 mm → **liikevara ≥ 15 mm** (karmin yläpää liukuvaksi, tiivistys joustavalla nauhalla). Ovikiskon on sallittava sama liike.

## 5 Reunapalkit 48x123 C24

Palkki on yhtenäinen x 5700…9917, tuet pilareilla; alkupää (x 5700) ei ole pystysuunnassa tuettu (nurkkalevy siirtää vain vaakavoimia). Vasa x = 5674 tukeutuu hirsien päihin.

**Takareuna**, pilarijako 1016:

- takareunapalkki, taivutus: 9.09 / 14.3 MPa = **64 %** OK (M_Ed = 1.10 kNm)
- takareunapalkki, leikkaus: 1.52 / 2.29 MPa = **67 %** OK (V_Ed = 4.01 kN)
- takareunapalkki, tukipaine pilarin päällä: 0.84 / 1.43 MPa = **59 %** OK (R = 5.9 kN)
- takareunapalkki, taipuma w_fin: 0.58 / 3.39 mm = **17 %** OK (raja L/300)
- takareunapalkki, lumen taipuma lasituksen/oven yläpuolella: 0.47 / 2.03 mm = **23 %** OK (raja min(L/500; 5 mm))

**Etureuna**, pilarijako 1524:

- etureunapalkki, taivutus: 11.0 / 14.3 MPa = **77 %** OK (M_Ed = 1.33 kNm)
- etureunapalkki, leikkaus: 1.98 / 2.29 MPa = **86 %** OK (V_Ed = 5.21 kN)
- etureunapalkki, tukipaine pilarin päällä: 1.22 / 1.43 MPa = **85 %** OK (R = 8.5 kN)
- etureunapalkki, taipuma w_fin: 2.32 / 5.08 mm = **46 %** OK (raja L/300)

## 6 Pilarit liimapuu GL30c 115x115

Pilarit nivelelliset molemmista päistä, nurjahduspituus = pilarin pituus (alapää -150, yläpää palkin alapinta). Yläpää tuettu kattolevyn ja tuulisiteiden kautta. Tuuli pilariin lasituksen/seinän kuormitusleveydeltä. Yhdistelyt: (a) 1,15G + 1,5S + 1,5·0,6W (keski­pitkä kmod 0,8 varmalla puolella), (b) 1,15G + 1,5·0,7S + 1,5W (lyhyt, kmod 0,9).

| pilari | L mm | λ_rel | k_c | N_Ed kN (a) | tuulen lev. mm | M_Ed kNm | käyttöaste | nosto N_Ed kN |
|---|---|---|---|---|---|---|---|---|
| takareuna x 6360 | 2158 | 0.99 | 0.78 | 4.1 | 1016 | 0.58 | 11 % | 1.3 |
| takareuna x 7376 | 2158 | 0.99 | 0.78 | 5.5 | 1016 | 0.58 | 11 % | 1.7 |
| takareuna x 8392 | 2158 | 0.99 | 0.78 | 5.6 | 1016 | 0.58 | 11 % | 1.3 |
| takareuna x 9408 | 2158 | 0.99 | 0.78 | 5.9 | 1543 | 0.88 | 16 % | 1.9 |
| etureuna x 6360 | 2158 | 0.99 | 0.78 | 5.1 | 209 | 0.12 | 4 % | 1.6 |
| etureuna x 7884 | 2158 | 0.99 | 0.78 | 8.5 | 209 | 0.12 | 6 % | 2.5 |
| etureuna x 9408 | 2158 | 0.99 | 0.78 | 6.4 | 209 | 0.12 | 5 % | 2.1 |
| pääty y 1046 (välipalkki) | 2492 | 1.14 | 0.65 | 12.2 | 527 | 0.40 | 13 % | 2.1 |
| pääty y 2100 (harjapalkki) | 2929 | 1.34 | 0.50 | 9.4 | 1054 | 1.11 | 23 % | 2.0 |
| pääty y 3154 (välipalkki) | 2492 | 1.14 | 0.65 | 12.2 | 1054 | 0.80 | 18 % | 2.1 |

Suurin käyttöaste 23 %. Nostovoima pilarin yläpäässä (0,9G – 1,5W), ilman jäykistyksen lisävoimia; ks. kohta 8.

## 6b Lasiseinän karmitolpat 90x90 GL30c (VE2)

Kantamaton karmitolppa, jänne lattiasta välipalkin alapintaan L = 2314, kuormitusleveys 1295 mm.

- karmitolppa, taivutus tuulesta: 7.01 / 24.8 MPa = **28 %** OK (M_Ed = 0.85 kNm)
- karmitolppa, taipuma tuulesta: 4.46 / 7.71 mm = **58 %** OK (raja L/300, lasivalmistajan raja tarkistetaan)

## 7 Jäykistys

Tuulikuorma katon tasoon (seinien yläpään osuus + katon pystyprojektio), c_f ≈ 0,85·(0,8 + 0,5):

- Tuuli etusivulle (y-suunta): A = 10.0 m² → F_y,k = 6.6 kN. Kattolevy (tuulisiteet) jakaa puolet hirsipäätyyn J (1. vasan välikappaleet ja kannakkeet) ja puolet päädyn vetotangoille.
- Tuuli päätyyn (x-suunta): A = 7.2 m² → F_x,k = 4.7 kN. Siirtyy palkkien kautta hirsipäätyyn J (kannakkeet veto/puristus) ja takaseinän levyjäykistykseen.

Tuulisiteet 40x2 (S250GD, reikärivi 3 x ø5): kattolevyn tukireaktio päädyssä H_Ed = 5.0 kN, jakautuu kahdelle lappeelle; sidekentän diagonaalin kulma sin θ = 0.77.

- tuulisiteen veto: 3.20 / 13.0 kN = **25 %** OK
  - Siteen pään kiinnitys: 5 ankkurinaulaa 4,0x40 (F_v,Rd = 0.80 kN/naula), vähintään 4.

Päädyn vetotangot ø12 (M12, lujuus 4.6, A_s = 84,3 mm²) kahdessa uloimmassa välissä: H = 2.5 kN per väli, väli 939 x 2056 mm.

- vetotangon veto: 5.96 / 24.3 kN = **25 %** OK
  - Vetotangon pystykomponentti pilarin alapäähän: nosto/puristus ±5.4 kN (lisätään pilarin ankkurointiin ja perustukseen).

Takaseinä (rankarunko 48x98 k600 + havuvaneri 12 mm), pituus 3.88 m, naulaus 2,8x50 k100 levyn reunoilla (F_f,Rd ≈ 0.48 kN/naula, EN 1995-1-1 9.2.4.2 menetelmä A):

- takaseinän levyjäykistys: 7.07 / 18.8 kN = **38 %** OK (koko x-suuntainen tuuli takaseinälle)
  - Seinän päätytolpan ankkurointi (nosto): 3.9 kN.
- Hirsipäädyn kannakkeet: x-suuntainen tuuli (puolet kattotasoon, jaettuna 3 kannakkeelle) N_Ed = ±1.2 kN / kannake; y-suuntainen tuuli 1. vasan välikappaleille ja kannakkeille yhteensä 5.0 kN.

## 8 Liitokset

**K1 Väli- ja harjapalkin teräskannake hirsipäätyyn J.** Läpipultit M16 8.8 aluslevyin, paksu teräslevy (t ≥ 8 mm) yksileikkeisenä, kuorma kohtisuoraan hirren syitä vastaan: f_h,90,k = 13.9 MPa (ρ_k = 320, hirsi t = 130 mm), M_y,Rk = 324 Nm → F_v,Rk = 15.3 kN, F_v,Rd = 9.4 kN/pultti.

- kannake, pystykuorma, 2 pulttia: 8.81 / 18.9 kN = **47 %** OK (välipalkki mitoittaa)
  - Lisäksi aksiaalivoima ±1.2 kN (pultit vedossa aluslevyjen kautta, puristus hyllyn kautta) ja nosto 1.4 kN. Pultit eri hirsikerroksiin, reunaetäisyys hirren yläpinnasta ≥ 4d = 64 mm, väli ≥ 4d. **Edellyttää, että kannakkeen kohdalla on hirttä** (ei kevytrakenteista päätykolmiota) – tarkistetaan.

**Ankkurinaula 4,0x40** teräslevyn läpi (ohut levy): F_v,Rk ≈ min(0,4·f_h·t·d; 1,15·√(2·M_y·f_h·d)) ≈ 1,15 kN → F_v,Rd = 0.80 kN (tuuli, kmod 0,9). Valmistajan ilmoittamia arvoja voi käyttää.

**K2 Vasa – palkki (kattotuoliankkuri jokaisessa risteyksessä).** Mitoittava nostovoima (0,9G – 1,5W) suurimmalla kuormitusleveydellä:

| tuki | nosto F_Ed kN | ankkurinauloja vähintään (yhteensä vasaan + palkkiin / 2) |
|---|---|---|
| reunapalkki | 1.43 | 2 |
| välipalkki | 0.82 | 2 |
| harjapalkki | 0.40 | 2 |

**K3 Palkki – pilari ja K4 pilari – antura.** Palkin pää pilarin päällä, sivulevyt tai pilarihattu naulattuna/pultattuna, pilarikenkä (esim. säädettävä, kuumasinkitty) ankkuroitu anturaan kemiallisella ankkurilla M12. Mitoittavat voimat:

| pilari | puristus N_Ed kN | nosto N_Ed kN (sis. vetotangot) |
|---|---|---|
| takareuna x 6360 | 4.1 | 1.3 |
| takareuna x 7376 | 5.5 | 1.7 |
| takareuna x 8392 | 5.6 | 1.3 |
| takareuna x 9408 | 5.9 | 7.3 |
| etureuna x 6360 | 5.1 | 1.6 |
| etureuna x 7884 | 8.5 | 2.5 |
| etureuna x 9408 | 6.4 | 7.5 |
| pääty y 1046 (välipalkki) | 12.2 | 7.5 |
| pääty y 2100 (harjapalkki) | 9.4 | 2.0 |
| pääty y 3154 (välipalkki) | 12.2 | 7.5 |

Vaakavoima pilarin alapäässä ≤ puolet tuulikuormasta pilarille; pilarikengän leikkauskestävyys ≥ 2 kN.

**K5 Lattian pituuspalkit laatan reunaan**: kulmateräs ja betoniruuvit; mitoittava pystyreaktio kohdassa 9.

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

Poikkipalkit 48x123 kyll. k500, jänne 1083 (pituuspalkkien suurin väli 1179):

- poikkipalkki, taivutus: 6.92 / 11.6 MPa = **60 %** OK (M_Ed = 0.84 kNm (q tai Q))
- poikkipalkki, taipuma (ominais, välitön): 0.31 / 2.71 mm = **11 %** OK (raja L/400)

Pituuspalkit 2x48x123 kyll., suurin kuormitusleveys 1179 mm. Tukilinjat: terassin kohdalla laatan pääty x 6302 + anturat x 7376, 8392, 9408; sen takana seinälinja J x 5465 + anturat x 6360, 7376, 8392, 9408.

- pituuspalkki, taivutus: 2.55 / 11.6 MPa = **22 %** OK (M_Ed = 0.62 kNm)
- pituuspalkki, taipuma (ominais, välitön): 0.19 / 2.68 mm = **7 %** OK (raja L/400)
- Pituuspalkin tukireaktio: välianturat 6.0 kN, laatan reunaan (K5) 2.3 kN.

## 10 Perustukset

Oletus: routiva maa, anturan alapinta routimattomassa syvyydessä D = 1.8 m maanpinnasta (ei routaeristystä), maapohjan kantokestävyys σ_Rd = 100 kPa. Valuputki ø250 + anturalaatta (t = 250). Putken ympärille routimaton täyttö (sora/murske) ja kaksinkertainen muovikalvo tai liukuputki routanousun tartunnan katkaisemiseksi.

**Pilarin antura 600 x 600** (oma paino 4.0 kN, maa anturan päällä 8.2 kN):

- pilarin antura, pohjapaine: 46.5 / 100 kPa = **47 %** OK (N_Ed = 16.8 kN)
- pilarin antura, nosto (0,9·(antura + maa)): 7.50 / 11.0 kN = **68 %** OK (nosto sis. vetotankojen pystykomponentin)

**Lattian pilarianturat 400 x 400** (oma paino 2.8 kN, maa anturan päällä 2.9 kN):

- lattian pilarianturat, pohjapaine: 57.8 / 100 kPa = **58 %** OK (N_Ed = 9.2 kN)

Ilman anturalaattaa ø250-putken pohjapaine ylittäisi σ_Rd:n lattian kuormillakin – anturalaatta tarvitaan. Routaeristetty matala perustus (RIL 261-2013) tai ruuviperustus ovat vaihtoehtoja; ruuvipaalun puristus-, veto- ja routanousukestävyys osoitetaan valmistajan mitoituksella yllä olevilla voimilla.

## 11 Yhteenveto

| tunnus | kohde | käyttöaste | tila |
|---|---|---|---|
| V1 | vasa, taivutus | 50 % | OK |
| V2 | vasa, leikkaus | 45 % | OK |
| V3 | vasa, taivutus nostossa (tuuli, SC2 lyhyt) | 18 % | OK |
| V4 | vasa, taipuma w_fin, kenttä | 20 % | OK |
| V4 | vasa, taipuma w_fin, räystäsuloke | 93 % | OK |
| P1 | välipalkki, taivutus (yläreuna tuettu vasoilla k900, k_crit = 1) | 54 % | OK |
| P2 | välipalkki, leikkaus | 47 % | OK |
| P3 | välipalkki, nosto, alareuna tukematon (λ_rel,m = 0.62, k_crit = 1.00) | 8 % | OK |
| P4 | välipalkki, tukipaine pilarin päällä (l_ef = 115+30) | 56 % | OK |
| P5 | välipalkki, tukipaine kannakkeen hyllyllä (hylly 100 mm) | 45 % | OK |
| P6 | välipalkki, taipuma w_fin | 82 % | OK |
| P1 | harjapalkki, taivutus (yläreuna tuettu vasoilla k900, k_crit = 1) | 42 % | OK |
| P2 | harjapalkki, leikkaus | 36 % | OK |
| P3 | harjapalkki, nosto, alareuna tukematon (λ_rel,m = 0.62, k_crit = 1.00) | 8 % | OK |
| P4 | harjapalkki, tukipaine pilarin päällä (l_ef = 115+30) | 43 % | OK |
| P5 | harjapalkki, tukipaine kannakkeen hyllyllä (hylly 100 mm) | 35 % | OK |
| P6 | harjapalkki, taipuma w_fin | 64 % | OK |
| R1 | takareunapalkki, taivutus | 64 % | OK |
| R2 | takareunapalkki, leikkaus | 67 % | OK |
| R3 | takareunapalkki, tukipaine pilarin päällä | 59 % | OK |
| R4 | takareunapalkki, taipuma w_fin | 17 % | OK |
| R5 | takareunapalkki, lumen taipuma lasituksen/oven yläpuolella | 23 % | OK |
| R1 | etureunapalkki, taivutus | 77 % | OK |
| R2 | etureunapalkki, leikkaus | 86 % | OK |
| R3 | etureunapalkki, tukipaine pilarin päällä | 85 % | OK |
| R4 | etureunapalkki, taipuma w_fin | 46 % | OK |
| C1 | pilari takareuna x 6360, puristus + taivutus | 11 % | OK |
| C1 | pilari takareuna x 7376, puristus + taivutus | 11 % | OK |
| C1 | pilari takareuna x 8392, puristus + taivutus | 11 % | OK |
| C1 | pilari takareuna x 9408, puristus + taivutus | 16 % | OK |
| C1 | pilari etureuna x 6360, puristus + taivutus | 4 % | OK |
| C1 | pilari etureuna x 7884, puristus + taivutus | 6 % | OK |
| C1 | pilari etureuna x 9408, puristus + taivutus | 5 % | OK |
| C1 | pilari pääty y 1046 (välipalkki), puristus + taivutus | 13 % | OK |
| C1 | pilari pääty y 2100 (harjapalkki), puristus + taivutus | 23 % | OK |
| C1 | pilari pääty y 3154 (välipalkki), puristus + taivutus | 18 % | OK |
| L1 | karmitolppa, taivutus tuulesta | 28 % | OK |
| L2 | karmitolppa, taipuma tuulesta | 58 % | OK |
| J1 | tuulisiteen veto | 25 % | OK |
| J2 | vetotangon veto | 25 % | OK |
| J3 | takaseinän levyjäykistys | 38 % | OK |
| K1 | kannake, pystykuorma, 2 pulttia | 47 % | OK |
| L3 | kansilauta 28x120, poikkipalkit k500 (valittu, poikkeama – ks. selostus) | 135 % | poikkeama |
| L5 | poikkipalkki, taivutus | 60 % | OK |
| L6 | poikkipalkki, taipuma (ominais, välitön) | 11 % | OK |
| L7 | pituuspalkki, taivutus | 22 % | OK |
| L8 | pituuspalkki, taipuma (ominais, välitön) | 7 % | OK |
| F1 | pilarin antura, pohjapaine | 47 % | OK |
| F2 | pilarin antura, nosto (0,9·(antura + maa)) | 68 % | OK |
| F1 | lattian pilarianturat, pohjapaine | 58 % | OK |

