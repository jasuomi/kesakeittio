# Rakenneselostus – kesäkeittiö saunan päätyyn

Päivitetty 12.12.2026. Valittu vaihtoehto **VE2A** (lasiseinä välipalkin linjassa, edessä avoin katos, terassi katkaistu). Laskelma: `statiikkalaskelma.md` (skripti `skriptit/statiikka.py`). Piirustukset: `kesakeittio_VE2/kesakeittio_VE2A_*` (arkki 4 = perustussuunnitelma). Laskelmat ja detaljit tarkastettu 12.12.2026 (suunnittelija); tarvittaessa tarkennetaan myöhemmin. Rakennuslupaa ei tarvita (tilaaja).

## 1 Kohde ja rakennejärjestelmä

Avoin/lasitettu puurunkoinen kesäkeittiö (4,0 x 5,6 m) olemassa olevan hirsisaunan (v. 1990) päädyn J jatkeena, lämmittämätön. Harjakatto 22,5° nykyisen harjan linjassa, valokate.

- **Pystykuormat**: valokate → ruoteet → vasat 48x98 k900 → väli- ja harjapalkit liimapuu GL30c 90x225 (jänne 3,79 m, tuet hirsipääty J teräskannakkein ja päätypilari) sekä reunapalkit 48x123 (pilareilla) → pilarit GL30c 115x115 → pilarikengät → teräsbetoninen anturapalkki routaeristetyn sorapatjan päällä.
- **Jäykistys**: kattotason X-tuulisiteet 40x2 molemmissa lappeissa (levyrakenne) tukeutuvat hirsipäätyyn J (kannakkeet, 1. vasan välikappaleet, nurkkalevy) ja päädyssä vetotankoihin ø12 kahdessa uloimmassa pilarivälissä. Pituussuunnassa lisäksi takaseinän vanerijäykistys. Pilarit nivelellisiä.
- **Lattia**: kansilauta 28x120 → poikkipalkit 48x123 k500 → pituuspalkit 48x123 → laatan reuna ja pilarianturat; runko kyllästetty, tuulettuva.

## 2 Suunnitteluperusteet

- Eurokoodit SFS-EN 1990, 1991-1-1, 1991-1-3, 1991-1-4, 1995-1-1, 1993-1-1/1-8, 1997-1 ja Suomen kansalliset liitteet. Seuraamusluokka CC1, suunnittelukäyttöikä 50 v.
- Käyttöluokat: katto- ja runkorakenteet SC2 (katettu, ulkoilma), lattiarunko ja kansi SC3. Lattiarunko ja kansi painekyllästettyä (runko maan läheisyydessä luokka A).
- Materiaalit: sahatavara C24 (lujuuslajiteltu, CE), liimapuu GL30c, teräsosat kuumasinkittyjä, pultit 8.8 HDG, betoni C25/30 XC2/XF1.

## 3 Lähtötiedot ja oletukset

Oletukset (OLETUS) ovat varovaisia arvoja, joilla laskelma on tehty; ne tarkennetaan tuotevalinnan yhteydessä ja skripti ajetaan uudelleen.

| suure | arvo | peruste / tila |
|---|---|---|
| lumikuorma maassa s_k | 2.5 kN/m² | Äänekoski (tilaajan tieto 11.12.2026), SFS-EN 1991-1-3 NA:n kartta |
| tuulen perusnopeus v_b,0 | 21.0 m/s | Suomen NA, mantereella 21 m/s |
| maastoluokka | I | suojainen lahti, avautuu pohjoiseen; pohjoistuuli veden yli (tilaajan tieto 12.12.2026) |
| kuormakerroin K_FI | 1.0 | CC1 sallisi 0,9 - käytetty 1,0 (varmalla puolella) |
| katon omapaino (kate+ruoteet+vasat), lappeen pinta-alaa kohti | 0.25 kN/m² | valokate ~0,05; varaa raskaammalle katteelle |
| katon omapaino nostotarkastelussa | 0.1 kN/m² | kevyin valokate |
| katon nettopainekerroin, nosto (pääosa) | -1.2 | OLETUS - avoin katos lasiseinän edessä |
| nettopainekerroin, räystäsulokkeet | -1.8 | OLETUS - alapinnan ylipaine + yläpinnan imu |
| seinän nettopainekerroin (ulko 0,8 + sisä 0,3) | 1.1 | pilarien ja karmien taivutus |
| lattian omapaino (kansi + runko) | 0.3 kN/m² |  |
| lattian hyötykuorma q_k | 2.5 kN/m² | luokka A, parvekkeita/terasseja vastaava 2,5 |
| lattian pistekuorma Q_k (50x50) | 2.0 kN | luokka A |
| kesäkeittiön pohja (valmis) | sorapatja + XPS + murske | tilaajan tieto 26.11.2026: patja ja eriste ulottuvat riittävän kauas |
| murskepinnan korko (lattialaatan pinta ±0) | -220 mm | tilaajan mittaus 11.12.2026 (ennen arvio -300) |
| murske 0/32 eristeen päällä | 150 mm | tilaajan tieto |
| XPS-eriste (Finnfoam) sorapatjan päällä | 100 mm | tilaajan tieto |
| XPS:n puristuskestävyys pitkäaikaiselle kuormalle, mitoitusarvo | 90 kPa | Finnfoam F-300 (tilaajan tieto 26.11.); mitoitusarvo pitkäaikaiselle kuormalle, tarkistetaan valmistajan arvosta |
| T-anturapalkin jalan leveys (eristeen päällä, 50 mm murskeen alla) | 600 mm | ehdotus |
| jalan korkeus | 100 mm | ehdotus |
| T-anturapalkin varren leveys (näkyvä osa) | 220 mm | ehdotus |
| varren korkeus (-0,270 ,,, -0,130) | 140 mm | johdettu murskepinnasta |
| lattian anturaharkko B x B x 100 upotettuna eristeen päälle | 400 mm | ehdotus |
| hirren paksuus päädyssä J | 150 mm | tilaajan mittaus 11.12.2026; kannakkeiden kohdalla hirttä |
| hirren ominaistiheys (C18 vastaava) | 320 kg/m³ | vanha hirsi, varmalla puolella |
| pilarin alapään korko (pilarikengän yläpinta) | -100 mm | anturapalkin yläpinta -0,130 |

**Lumikuorman herkkyys**: suurin käyttöaste katon palkeista, vasoista ja pilareista, kun väli- ja harjapalkit ovat GL30c 90x225 ja muut oletukset pysyvät:

| s_k kN/m² | suurin käyttöaste |
|---|---|
| 2.00 | 70 % |
| 2.50 | 85 % |
| 2.75 | 93 % |
| 3.00 | 100 % |
| 3.50 | 115 % |

## 4 Mitoituksen tulokset

| kohde | käyttöaste | tila |
|---|---|---|
| vasa, taivutus | 46 % | OK |
| vasa, leikkaus | 41 % | OK |
| vasa, taivutus nostossa (tuuli, SC2 lyhyt) | 18 % | OK |
| vasa, taipuma w_fin, kenttä | 19 % | OK |
| vasa, taipuma w_fin, räystäsuloke | 85 % | OK |
| välipalkki, taivutus (yläreuna tuettu vasoilla k900, k_crit = 1) | 46 % | OK |
| välipalkki, leikkaus | 44 % | OK |
| välipalkki, nosto, alareuna tukematon (λ_rel,m = 0.61, k_crit = 1.00) | 7 % | OK |
| välipalkki, tukipaine pilarin päällä (l_ef = 115+30) | 52 % | OK |
| välipalkki, tukipaine kannakkeen hyllyllä (hylly 100 mm) | 40 % | OK |
| välipalkki, taipuma w_fin | 67 % | OK |
| harjapalkki, taivutus (yläreuna tuettu vasoilla k900, k_crit = 1) | 36 % | OK |
| harjapalkki, leikkaus | 34 % | OK |
| harjapalkki, nosto, alareuna tukematon (λ_rel,m = 0.61, k_crit = 1.00) | 7 % | OK |
| harjapalkki, tukipaine pilarin päällä (l_ef = 115+30) | 40 % | OK |
| harjapalkki, tukipaine kannakkeen hyllyllä (hylly 100 mm) | 31 % | OK |
| harjapalkki, taipuma w_fin | 52 % | OK |
| takareunapalkki, taivutus | 70 % | OK |
| takareunapalkki, leikkaus | 68 % | OK |
| takareunapalkki, tukipaine pilarin päällä | 61 % | OK |
| takareunapalkki, taipuma w_fin | 13 % | OK |
| takareunapalkki, lumen taipuma lasituksen/oven yläpuolella | 16 % | OK |
| etureunapalkki, taivutus | 70 % | OK |
| etureunapalkki, leikkaus | 75 % | OK |
| etureunapalkki, tukipaine pilarin päällä | 71 % | OK |
| etureunapalkki, taipuma w_fin | 36 % | OK |
| pilari takareuna x 6362, puristus + taivutus | 10 % | OK |
| pilari takareuna x 7328, puristus + taivutus | 10 % | OK |
| pilari takareuna x 8292, puristus + taivutus | 10 % | OK |
| pilari takareuna x 9258, puristus + taivutus | 15 % | OK |
| pilari etureuna x 6512, puristus + taivutus | 4 % | OK |
| pilari etureuna x 7885, puristus + taivutus | 5 % | OK |
| pilari etureuna x 9258, puristus + taivutus | 5 % | OK |
| pilari pääty y 1046 (välipalkki), puristus + taivutus | 12 % | OK |
| pilari pääty y 2100 (harjapalkki), puristus + taivutus | 22 % | OK |
| pilari pääty y 3154 (välipalkki), puristus + taivutus | 17 % | OK |
| karmitolppa, taivutus tuulesta | 27 % | OK |
| karmitolppa, taipuma tuulesta | 56 % | OK |
| päädyn ylätuki, taivutus tuulesta | 18 % | OK |
| päädyn ylätuki, taipuma tuulesta (yläkisko) | 42 % | OK |
| tuulisiteen veto | 24 % | OK |
| vetotangon veto | 24 % | OK |
| takaseinän levyjäykistys | 38 % | OK |
| kannake, pultit hirteen: 4 x M16, leikkaus 1.9 kN + veto 1.24 kN / pultti | 4 % | OK |
| kannake, palkin 2 x M12 (sivulevyt 6, kaksileikkeinen) | 7 % | OK |
| kannake, sivulevyjen hitsit taustalevyyn (a4, 4 x 150) | 3 % | OK |
| kattotuoliankkuri, 4 + 4 ankkurinaulaa 4,0x40 | 45 % | OK |
| pilarihattu, pilarin pään puristus (syiden suuntaan) | 5 % | OK |
| pilarihattu, palkin tukipaine pohjalevyllä | 23 % | OK |
| pilarihattu, nosto: 2 x M12 palkin ja 2 x M12 pilarin läpi | 8 % | OK |
| reunapalkin pilarihattu, nosto: 1 x M10 reunapalkin läpi | 40 % | OK |
| pilarikenkä, ankkurit: betonin kartiomurto (veto) | 48 % | OK |
| pilarikenkä, ankkurit: sidosmurto (veto) | 67 % | OK |
| pilarikenkä, ankkurit: reunamurto (leikkaus kohti reunaa c₁) | 31 % | OK |
| pilarikenkä, ankkurit: veto + leikkaus | 72 % | OK |
| pilarikenkä, pilarin 2 x M12 keskilevyn läpi (nosto) | 24 % | OK |
| vetotangon pää, levy pilariin 2 x M12 8.8 läpipultti | 44 % | OK |
| päädyn ylätuki, kiinnitys pilariin 2 x ruuvi 8x160 (tuulen imu) | 19 % | OK |
| 1. vasan välikappale hirteen, kulmalevy 2 x ruuvi 8x120 | 65 % | OK |
| kansilauta 28x120, poikkipalkit k500 (valittu, poikkeama – ks. selostus) | 135 % | poikkeama, ks. 5 |
| poikkipalkki, taivutus | 55 % | OK |
| poikkipalkki, taipuma (ominais, välitön) | 9 % | OK |
| pituuspalkki, taivutus | 63 % | OK |
| pituuspalkki, leikkaus | 82 % | OK |
| pituuspalkki, tukipaine teräsjalan U-kengällä (48 x 100) | 54 % | OK |
| pituuspalkki, taipuma (ominais, välitön) | 21 % | OK |
| pituuspalkin kulmateräs laattaan, betoniruuvi veto + leikkaus | 55 % | OK |
| kulmateräs L100x100x8, hyllyn taivutus | 31 % | OK |
| anturapalkki, paikallinen pohjapaine eristeelle (L = 1.0 m pilarin alla) | 35 % | OK |
| anturapalkki, nosto koko U-palkille (0,9 × paino) | 78 % | OK |
| anturapalkki, paikallinen nosto (paino 2.0 m matkalta) | 58 % | OK |
| anturapalkki, pituussuuntainen taivutus (2 T12 varren yläosassa ja jalassa) | 28 % | OK |
| anturapalkin jalka, poikittainen taivutus (uloke 328 mm, T10 k200) | 18 % | OK |
| lattian harkko, puristus eristeelle | 39 % | OK |

## 5 Havainnot ja muutokset luonnokseen

- **Väli- ja harjapalkit muutettu: 2x48x198 C24 → liimapuu GL30c 90x225** (24.11.2026). Alkuperäinen pari ei riittänyt oletetulla lumikuormalla (taivutus ja taipuma; vasat ovat jatkuvia, joten välipalkki saa n. 1,25-kertaisen kuorman). Vertailu:

| palkki | taivutus KA | taipuma KA | välipalkin liike mm | alapinta alempana mm | tila |
|---|---|---|---|---|---|
| 2x48x198 C24 (alkup. luonnos) | 89 % | 108 % | 12 | 0 | ei riitä |
| 2x48x223 C24 | 71 % | 76 % | 9 | 25 | OK |
| 3x48x198 C24 | 60 % | 74 % | 8 | 0 | OK |
| GL30c 90x225 (valittu) | 46 % | 67 % | 8 | 27 | OK |
| GL30c 115x225 | 36 % | 53 % | 6 | 27 | OK |

  Yläpinnan korko pysyy, alapinta laskee 27 mm: välipalkin alapinta +2.342, liukuoven aukko n. 2240. Palkki 90 leveä pilarin 115 päällä – pilarihattu/sivulevyt mitoitetaan 90-leveälle palkille.
- **Päätykolmio umpilaudoitettu** (11.12.2026, ennen kiinteä lasi): runko 48x98 k600 ylätuen päällä, naulausrimat ja peiterimalaudoitus, ei vaneria; ylätuki jatkettu myös etummaiseen väliin. Päädyn vaakavoimat kulkevat perustukselle ylätuen alapuolella, joten vetotangot säilyvät; vanerillakin kolmion kehävaikutus olisi vain n. 12 % tankojen jäykkyydestä, joten vaneri jätettiin pois (tilaajan valinta 11.12.) eikä kolmiota lasketa jäykistykseen.
- **Kansilauta 28x120, poikkipalkit k500 – tilaajan valinta 24.11.2026, poikkeama.** Pistekuorma Q_k = 2,0 kN yhdelle laudalle ei täyty (yksi lauta, SC3). Vaihtoehdot: 28x120 k350 94 %; 28x145 k400 89 %; 34x120 k500 92 % (lattia +6 mm). Jako k500 vastaa terasseilla yleistä käytäntöä (k500–600), ja tasaisen hyötykuorman osalta lattia riittää; paikallinen pistekuorma voi taivuttaa yksittäistä lautaa. Poikkeama on hyväksytty (suunnittelija 12.12.2026); tarvittaessa jako k350.
- Väli- ja harjapalkkien kannakkeisiin hirsipäätyyn tarvitaan vähintään 4 läpipulttia M16 8.8 / kannake (hirren paksuus 150 mm, kannakkeiden kohdalla hirttä – tilaajan tieto 11.12.).
- Välipalkin taipuma lasiseinän asennuksen jälkeen ≈ 8 mm → lasiseinän ja liukuoven yläliitokseen liikevara ≥ 15 mm.
- Katossa mitoittaa vasan räystäsulokkeen taipuma; se riittää s_k ≤ 3,0 kN/m² asti. Suuremmalla lumikuormalla vasajako k600 tai vasa 48x123.
- Kevyt valokate ei riitä painoksi tuulen nostoa vastaan: kaikki liitokset katteesta perustuksiin ankkuroidaan nostolle (kattotuoliankkurit, pilarihatut, pilarikengät, anturoiden paino).
- Perustukset (arkki 4): pohja on valmis routaeristetty sorapatja (XPS 100 + murske 150), joten syviä anturoita ei tehdä. Pilarit U-muotoisella teräsbetonisella T-anturapalkilla: jalka 600x100 eristeen päällä murskeen alla, näkyvä varsi 220x140 lattian reunan sisäpuolella (takalinjalla seinän ulkopinnan tasossa) – mikään perustuksen näkyvä osa ei tule lattian reunan yli (muutos 26.11.). Palkin paino vastustaa tuulen nostoa, vetotankojen voimat kumoutuvat päätypalkissa. Lattian välituet: harkot 400x400x100 upotettuina murskeen alle + säädettävät teräsjalat. Sorapatja ja eriste ulottuvat riittävän kauas (tilaajan tieto); eriste Finnfoam F-300.
- Lattian pituuspalkit siirretty pilarilinjoihin (y −8 / 1046 / 2100 / 3154 / 4208 + etulattian etureuna), jotta pilari ja palkki tukeutuvat samaan anturaan; palkki katkaistaan pilarin kohdalla.
- **Pituuspalkit yksinkertaisiksi 48x123** (12.12.2026, ennen 2x48x123): taivutus, leikkaus, taipuma ja tukipaine teräsjalan päällä riittävät (L7–L10). Poikkipalkkien palkkikengät pituuspalkin molemmin puolin: vastakkaisten kenkien naulat eivät saa osua toisiinsa (ankkurinaula 4,0x35 tai kengät porrastettuina naulareikien mukaan); säädettävän jalan U-kenkä 48 leveälle palkille.

## 6 Lähtötiedot ja avoimet tuotevalinnat

Saatu 11.–12.12.2026: Äänekoski (s_k = 2,5 kN/m²), hirsipäädyssä kannakkeiden kohdalla hirttä, hirsi 150 mm, laattojen paksuus ja kunto kunnossa, tiskiallas ja vesipiste takanurkkaan J-päädyn viereen (kevyt, ei omaa perustusta), harmaavesien käsittely toteutettu. Tontti on suojaisessa pohjoiseen avautuvassa lahdessa; pohjoistuuli pääsee veden yli rakennukseen → maastoluokka I säilytetään. Nykyisen katon räystään korko etunurkassa säädetään työmaalla.

Tarkennetaan tuotevalinnan yhteydessä:

1. Valokatteen tuote (alustavasti polykarbonaattiprofiililevy) → ruodejako, omapaino, kiinnitys (nosto).
2. Lasitus- ja liukuovijärjestelmä (alustavasti alumiinikehyksinen, 3-ratainen pääty) → taipumarajat, liikevarat, karmien kiinnitys.
3. Ankkureiden ja betoniruuvien tuotteet → ETA-arvot (K4, K5).

## 7 Työmaata koskevat ohjeet

- Keittiökaton liittymä nykyisen katon räystääseen (suunniteltu rako 40 mm, mitattuna n. 60 mm) tarkistetaan ja säädetään työmaalla; vesipelti liittymään.
- Pilarit ja palkit tuetaan väliaikaisesti vinotuin, kunnes tuulisiteet, vetotangot ja takaseinän levytys on asennettu ja kaikki ankkuroinnit tehty.
- Sorapatjan XPS-eristettä ei saa rikkoa eikä kuormittaa pistemäisesti: murske poistetaan anturapalkin jalan ja harkkojen kohdalta varoen eristeen pintaan asti, eristeen päälle muovikalvo, valun jälkeen murske palautetaan jalan ja harkkojen päälle (50 mm).
- Puuosat eivät saa olla maakosketuksessa; pilarin alapään ja anturan väliin pilarikenkä (rako ≥ 20 mm).
- Hirsipäädyn kiinnityskohdat avataan ja hirren kunto tarkistetaan ennen kannakkeiden asennusta.
