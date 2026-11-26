# Rakenneselostus – kesäkeittiö saunan päätyyn (luonnos)

Päivitetty 24.11.2026. Laskelmat: `statiikkalaskelma_VE1.md`, `statiikkalaskelma_VE2.md` (skripti `skriptit/statiikka.py`). Piirustukset: `kesakeittio_VE1/`, `kesakeittio_VE2/`. **Luonnos – lähtötiedoissa oletuksia; pätevä rakennesuunnittelija tarkistaa ja allekirjoittaa.**

## 1 Kohde ja rakennejärjestelmä

Avoin/lasitettu puurunkoinen kesäkeittiö (4,0 x 5,6 m) olemassa olevan hirsisaunan (v. 1990) päädyn J jatkeena, lämmittämätön. Harjakatto 22,5° nykyisen harjan linjassa, valokate.

- **Pystykuormat**: valokate → ruoteet → vasat 48x98 k900 → väli- ja harjapalkit liimapuu GL30c 90x225 (jänne 3,94 m, tuet hirsipääty J teräskannakkein ja päätypilari) sekä reunapalkit 48x123 (pilareilla) → pilarit GL30c 115x115 → pilarikengät → valuputki + anturalaatta.
- **Jäykistys**: kattotason X-tuulisiteet 40x2 molemmissa lappeissa (levyrakenne) tukeutuvat hirsipäätyyn J (kannakkeet, 1. vasan välikappaleet, nurkkalevy) ja päädyssä vetotankoihin ø12 kahdessa uloimmassa pilarivälissä. Pituussuunnassa lisäksi takaseinän vanerijäykistys. Pilarit nivelellisiä.
- **Lattia**: kansilauta 28x120 → poikkipalkit 48x123 k500 → pituuspalkit 2x48x123 → laatan reuna ja pilarianturat; runko kyllästetty, tuulettuva.

## 2 Suunnitteluperusteet

- Eurokoodit SFS-EN 1990, 1991-1-1, 1991-1-3, 1991-1-4, 1995-1-1, 1993-1-1/1-8, 1997-1 ja Suomen kansalliset liitteet. Seuraamusluokka CC1, suunnittelukäyttöikä 50 v.
- Käyttöluokat: katto- ja runkorakenteet SC2 (katettu, ulkoilma), lattiarunko ja kansi SC3. Lattiarunko ja kansi painekyllästettyä (runko maan läheisyydessä luokka A).
- Materiaalit: sahatavara C24 (lujuuslajiteltu, CE), liimapuu GL30c, teräsosat kuumasinkittyjä, pultit 8.8 HDG, betoni C25/30 XC2/XF1.

## 3 Lähtötiedot ja oletukset

Oletukset (OLETUS) ovat varovaisia arvoja, joilla laskelma on tehty; ne korvataan mitatuilla/kunnan arvoilla ja skripti ajetaan uudelleen.

| suure | arvo | peruste / tila |
|---|---|---|
| lumikuorma maassa s_k | 2.75 kN/m² | OLETUS - tarkistetaan sijaintikunnasta (SFS-EN 1991-1-3 NA) |
| tuulen perusnopeus v_b,0 | 21.0 m/s | Suomen NA, mantereella 21 m/s |
| maastoluokka | I | OLETUS - avoin järvenranta (varovainen mökkitontille) |
| kuormakerroin K_FI | 1.0 | CC1 sallisi 0,9 - käytetty 1,0 (varmalla puolella) |
| katon omapaino (kate+ruoteet+vasat), lappeen pinta-alaa kohti | 0.25 kN/m² | valokate ~0,05; varaa raskaammalle katteelle |
| katon omapaino nostotarkastelussa | 0.1 kN/m² | kevyin valokate |
| katon nettopainekerroin, nosto (pääosa) | -1.2 | OLETUS - VE2 avoin katos, VE1 aukot auki |
| nettopainekerroin, räystäsulokkeet | -1.8 | OLETUS - alapinnan ylipaine + yläpinnan imu |
| seinän nettopainekerroin (ulko 0,8 + sisä 0,3) | 1.1 | pilarien ja karmien taivutus |
| lattian omapaino (kansi + runko) | 0.3 kN/m² |  |
| lattian hyötykuorma q_k | 2.5 kN/m² | luokka A, parvekkeita/terasseja vastaava 2,5 |
| lattian pistekuorma Q_k (50x50) | 2.0 kN | luokka A |
| maapohjan kantokestävyys, mitoitusarvo | 100.0 kPa | OLETUS - maaperä tuntematon (routiva) |
| anturan alapinnan syvyys maanpinnasta | 1.8 m | OLETUS - routimaton syvyys ilman routaeristystä |
| täyttömaan tilavuuspaino | 17.0 kN/m³ |  |
| pilarin anturalaatta B x B | 600 mm | ehdotus (nosto ja kantavuus) |
| lattian pilarianturan anturalaatta B x B | 400 mm | ehdotus |
| hirren paksuus päädyssä J | 130 mm | OLETUS - mitataan |
| hirren ominaistiheys (C18 vastaava) | 320 kg/m³ | vanha hirsi, varmalla puolella |
| pilarin alapään korko (pilarikengän yläpinta) | -150 mm | OLETUS |

**Lumikuorman herkkyys**: suurin käyttöaste katon palkeista, vasoista ja pilareista, kun väli- ja harjapalkit ovat GL30c 90x225 ja muut oletukset pysyvät:

| s_k kN/m² | VE1 suurin KA | VE2 suurin KA |
|---|---|---|
| 2.00 | 70 % | 70 % |
| 2.50 | 85 % | 85 % |
| 2.75 | 93 % | 93 % |
| 3.00 | 100 % | 100 % |
| 3.50 | 115 % | 115 % |

## 4 Mitoituksen tulokset

| kohde | VE1 | VE2 | tila |
|---|---|---|---|
| vasa, taivutus | 50 % | 50 % | OK |
| vasa, leikkaus | 45 % | 45 % | OK |
| vasa, taivutus nostossa (tuuli, SC2 lyhyt) | 18 % | 18 % | OK |
| vasa, taipuma w_fin, kenttä | 20 % | 20 % | OK |
| vasa, taipuma w_fin, räystäsuloke | 93 % | 93 % | OK |
| välipalkki, taivutus (yläreuna tuettu vasoilla k900, k_crit = 1) | 54 % | 54 % | OK |
| välipalkki, leikkaus | 47 % | 47 % | OK |
| välipalkki, nosto, alareuna tukematon (λ_rel,m = 0.62, k_crit = 1.00) | 8 % | 8 % | OK |
| välipalkki, tukipaine pilarin päällä (l_ef = 115+30) | 56 % | 56 % | OK |
| välipalkki, tukipaine kannakkeen hyllyllä (hylly 100 mm) | 45 % | 45 % | OK |
| välipalkki, taipuma w_fin | 82 % | 82 % | OK |
| harjapalkki, taivutus (yläreuna tuettu vasoilla k900, k_crit = 1) | 42 % | 42 % | OK |
| harjapalkki, leikkaus | 36 % | 36 % | OK |
| harjapalkki, nosto, alareuna tukematon (λ_rel,m = 0.62, k_crit = 1.00) | 8 % | 8 % | OK |
| harjapalkki, tukipaine pilarin päällä (l_ef = 115+30) | 43 % | 43 % | OK |
| harjapalkki, tukipaine kannakkeen hyllyllä (hylly 100 mm) | 35 % | 35 % | OK |
| harjapalkki, taipuma w_fin | 64 % | 64 % | OK |
| takareunapalkki, taivutus | 64 % | 64 % | OK |
| takareunapalkki, leikkaus | 67 % | 67 % | OK |
| takareunapalkki, tukipaine pilarin päällä | 59 % | 59 % | OK |
| takareunapalkki, taipuma w_fin | 17 % | 17 % | OK |
| takareunapalkki, lumen taipuma lasituksen/oven yläpuolella | 23 % | 23 % | OK |
| etureunapalkki, taivutus | 64 % | 77 % | OK |
| etureunapalkki, leikkaus | 67 % | 86 % | OK |
| etureunapalkki, tukipaine pilarin päällä | 59 % | 85 % | OK |
| etureunapalkki, taipuma w_fin | 17 % | 46 % | OK |
| etureunapalkki, lumen taipuma lasituksen/oven yläpuolella | 23 % | – | OK |
| pilari takareuna x 6360, puristus + taivutus | 11 % | 11 % | OK |
| pilari takareuna x 7376, puristus + taivutus | 11 % | 11 % | OK |
| pilari takareuna x 8392, puristus + taivutus | 11 % | 11 % | OK |
| pilari takareuna x 9408, puristus + taivutus | 16 % | 16 % | OK |
| pilari etureuna x 6360, puristus + taivutus | 11 % | 4 % | OK |
| pilari etureuna x 7376, puristus + taivutus | 11 % | – | OK |
| pilari etureuna x 8392, puristus + taivutus | 11 % | – | OK |
| pilari etureuna x 9408, puristus + taivutus | 16 % | 5 % | OK |
| pilari pääty y 1046 (välipalkki), puristus + taivutus | 18 % | 13 % | OK |
| pilari pääty y 2100 (harjapalkki), puristus + taivutus | 23 % | 23 % | OK |
| pilari pääty y 3154 (välipalkki), puristus + taivutus | 18 % | 18 % | OK |
| tuulisiteen veto | 25 % | 25 % | OK |
| vetotangon veto | 25 % | 25 % | OK |
| takaseinän levyjäykistys | 38 % | 38 % | OK |
| kannake, pystykuorma, 2 pulttia | 47 % | 47 % | OK |
| kansilauta 28x120, poikkipalkit k500 (valittu, poikkeama – ks. selostus) | 135 % | 135 % | poikkeama, ks. 5 |
| poikkipalkki, taivutus | 56 % | 60 % | OK |
| poikkipalkki, taipuma (ominais, välitön) | 9 % | 11 % | OK |
| pituuspalkki, taivutus | 21 % | 22 % | OK |
| pituuspalkki, taipuma (ominais, välitön) | 7 % | 7 % | OK |
| pilarin antura, pohjapaine | 47 % | 47 % | OK |
| pilarin antura, nosto (0,9·(antura + maa)) | 68 % | 68 % | OK |
| lattian pilarianturat, pohjapaine | 55 % | 58 % | OK |
| pilari etureuna x 7884, puristus + taivutus | – | 6 % | OK |
| karmitolppa, taivutus tuulesta | – | 28 % | OK |
| karmitolppa, taipuma tuulesta | – | 58 % | OK |

## 5 Havainnot ja muutokset luonnokseen

- **Väli- ja harjapalkit muutettu: 2x48x198 C24 → liimapuu GL30c 90x225** (24.11.2026). Alkuperäinen pari ei riittänyt oletetulla lumikuormalla (taivutus ja taipuma; vasat ovat jatkuvia, joten välipalkki saa n. 1,25-kertaisen kuorman). Vertailu (VE1/VE2 samat):

| palkki | taivutus KA | taipuma KA | välipalkin liike mm | alapinta alempana mm | tila |
|---|---|---|---|---|---|
| 2x48x198 C24 (alkup. luonnos) | 106 % | 133 % | 16 | 0 | ei riitä |
| 2x48x223 C24 | 84 % | 94 % | 11 | 25 | OK |
| 3x48x198 C24 | 71 % | 91 % | 11 | 0 | OK |
| GL30c 90x225 (valittu) | 54 % | 82 % | 10 | 27 | OK |
| GL30c 115x225 | 43 % | 65 % | 8 | 27 | OK |

  Yläpinnan korko pysyy, alapinta laskee 27 mm: välipalkin alapinta +2.342, VE2 liukuoven aukko n. 2240. Palkki 90 leveä pilarin 115 päällä – pilarihattu/sivulevyt mitoitetaan 90-leveälle palkille.
- **Kansilauta 28x120, poikkipalkit k500 – tilaajan valinta 24.11.2026, poikkeama.** Pistekuorma Q_k = 2,0 kN yhdelle laudalle ei täyty (yksi lauta, SC3). Vaihtoehdot: 28x120 k350 94 %; 28x145 k400 89 %; 34x120 k500 92 % (lattia +6 mm). Jako k500 vastaa terasseilla yleistä käytäntöä (k500–600), ja tasaisen hyötykuorman osalta lattia riittää; paikallinen pistekuorma voi taivuttaa yksittäistä lautaa. Rakennesuunnittelija hyväksyy poikkeaman tai osoittaa sen kuorman jakautumisella; muussa tapauksessa jako k350.
- Väli- ja harjapalkkien kannakkeisiin hirsipäätyyn tarvitaan vähintään 2 läpipulttia M16 8.8 / kannake (oletettu hirren paksuus 130 mm). Hirsipäädyn rakenne kannakkeiden kohdalla on varmistettava.
- VE2: välipalkin taipuma lasiseinän asennuksen jälkeen ≈ 10 mm → lasiseinän ja liukuoven yläliitokseen liikevara ≥ 15 mm.
- Katossa mitoittaa vasan räystäsulokkeen taipuma; se riittää s_k ≤ 3,0 kN/m² asti. Suuremmalla lumikuormalla vasajako k600 tai vasa 48x123.
- Kevyt valokate ei riitä painoksi tuulen nostoa vastaan: kaikki liitokset katteesta perustuksiin ankkuroidaan nostolle (kattotuoliankkurit, pilarihatut, pilarikengät, anturoiden paino).
- Pilarianturoihin tarvitaan anturalaatta; pelkkä ø250 valuputki ei riitä kantavuudeltaan eikä nostoa vastaan, ja putken routatartunta on katkaistava.

## 6 Puuttuvat lähtötiedot (vaikutus laskelmaan)

1. Vaihtoehto VE1 / VE2A / VE2B – laskelma kattaa kaikki; valinnan jälkeen ylimääräinen poistetaan.
2. Kunta/sijainti → s_k, maastoluokka, routasyvyys (D_routa).
3. Maaperä ja pohjavesi → σ_Rd, routivuus, perustustapa.
4. Mittaukset: laattojen paksuus ja reunat, hirsipäädyn J rakenne ja hirren paksuus kannakkeiden kohdalla, nykyisen katon alapinnan korko ja räystäs.
5. Valokatteen tuote → ruodejako, omapaino, kiinnitys (nosto).
6. Lasitus- ja liukuovijärjestelmä → taipumarajat, liikevarat, karmien kiinnitys.
7. Raskaat varusteet → paikalliset vahvistukset ja omat perustukset.
8. Rakennuslupa ja kunnan vaatimus rakennesuunnittelijasta.

## 7 Työmaata koskevat ohjeet (alustava)

- Pilarit ja palkit tuetaan väliaikaisesti vinotuin, kunnes tuulisiteet, vetotangot ja takaseinän levytys on asennettu ja kaikki ankkuroinnit tehty.
- Anturat valetaan routimattomaan syvyyteen tai routaeristetään; kaivannon pohja tiivistetään, routivaa maata ei käytetä täyttöön anturoiden ympärillä.
- Puuosat eivät saa olla maakosketuksessa; pilarin alapään ja anturan väliin pilarikenkä (rako ≥ 20 mm).
- Hirsipäädyn kiinnityskohdat avataan ja hirren kunto tarkistetaan ennen kannakkeiden asennusta.
