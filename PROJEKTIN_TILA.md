# Kesäkeittiö – projektin tila

Päivitetty 11.12.2026. Tiedostorakenne: ks. `LUEMINUT.md`. GitHub: yksityinen repo `jasuomi/kesakeittio` (branch main, pushaus käyttäjällä).

## Kohde

Kesäkeittiö olemassa olevan hirsisaunan (valmistunut 1990) päätyyn J. Pohjana lupapiirustukset (`../Leimatut rakennuslupapiirustukset.pdf`, sivut 15–17), uudelleenpiirretty `nykytila/`-kansioon.

**Koordinaatit** (kaikissa skripteissä): origo linjojen G/B leikkauksessa, x = rakennuksen pituussuunta (G=0, H=2400, J=5400), y = poikittain (B=0 etuseinä, E=4200 takaseinä). Korot: 0.000 = alimman hirren alapinta = pohjalaatan yläpinta. Nykyinen katto 22,5°, harja N+3.300 linjalla y=2100, räystäät y=−600 / 4800, päädyn räystäs x=6000; kuistin katon jatke x 6000–6410 säilyy. Kuisti ja terassi +0.122 (runko + kansilauta 122, mitattu 11.12.; lupapiirustuksissa +0.165), terassilaatta x ≤ 6305, y ≤ 1675 (ulkonema 840 × leveys 1740, mitattu; leveys oletettu etuseinän linjasta y −65) (sen takana laatta päättyy seinälinjaan J, x=5465).

## Sovitut ratkaisut (VE2A)

| Osa | Ratkaisu |
|---|---|
| Pituus | 4000 päätyseinän J ulkopinnasta (x 5465 → 9465) |
| Leveys | laatan takareuna y=4265 → etureuna y=−690 (4955; etulattia 625 = 5 lautaa etuseinän ulkopinnasta y=−65, muutettu 26.11.) |
| Etulattia | terassin uloke etuseinän edestä (670) ja etuportaat puretaan (26.11.); lattia +0.028 alkaa seinälinjasta, 5 × (120 + 5) = 625 koko pituudelta, alkaa x=2430; kuisti (sisäsyvennys) ja J-päädyn terassiosa jäävät +0.122 → askelma 94 seinälinjassa |
| Lattia | kansilauta 28×120 kyll. pituussuuntaan, yläpinta **+0.028**; runko yläpinta **±0.000 = laatan yläpinta** (korjattu 14.11.) |
| Lattiarunko | pituuspalkit **48×123** (12.12., ennen 2×48×123; taivutus 63 %, leikkaus 82 %, taipuma 21 %, tukipaine teräsjalalla 54 %; materiaali 96 → 75 jm) (6 linjaa: etulattian etureuna y −666 + pilarilinjat y −8/1046/2100/3154/4208 (26.11.), katkaistaan pilarin kohdalla; kiinnitys laatan reunaan: terassin kohdalla laatan päätyyn x=6305, sen takana seinälinjaan J), poikkipalkit 48×123 k500 väliin palkkikengillä, reunapalkki terassilaatan takareunaan, perustukset: T-anturapalkki (pilarilinjat) + upotetut harkot 400×400×100 ja säädettävät teräsjalat, ks. alla |
| Pilarit | liimapuu 115×115, takareunassa 4 (jako 966), etureunassa 3 (jako 1374, 1. pilari x 6512 eli 150 mm sisempänä terassilaatan päädystä, 26.11.), päädyssä 5 (jako 1054); **päätypilarien ulkopinta 150 mm lattian reunasta sisään** (26.11., `GABLE_IN`), pilarilinja x = 9257,5 |
| Katto | 22,5°, harja nykyisen linjassa, yläpinta +3.130 (40 mm nykyisen katon alapinnan alla), räystäs +2.012, päätyräystäs x 9920 (12.12.: ulkoreuna 535 kolmion verhouksesta kuten saunan päädyssä, ennen x 9965 = 580 / 650 pilarilinjasta); valokate, ruoteet 25×50 tai 22×100, vasat 48×98 k900 |
| Palkit | väli- ja harjapalkit **liimapuu GL30c 90×225** (valittu 24.11., ennen 2×48×198 C24; jänne 3,79 m, uloke päätyyn 615 (12.12., ennen 660), kiinnitys hirsipäätyyn teräskannakkeilla, välipalkin alapinta +2.342), reunapalkit C24 48×123 (alapinta +2.008, vapaa korkeus lattiasta 1980) |
| Takaseinä | umpi koko korkeudelta rakennuksen seinään asti, rankarunko 48×98 k600 + havuvaneri 12 mm + ulkoverhous |
| Jäykistys | kattotason X-tuulisiteet 40×2 molempiin lappeisiin; kannakkeet hirsipäätyyn myös veto/puristus/sivuttaisvoimalle; 1. vasa välikappaleilla hirsien päihin (y 1350, 2850); takareunapalkki nurkkalevyllä E/J-nurkkaan; päädyn uloimmissa väleissä vetotangot ø12 ristiin; nostoankkuroinnit; väliaikainen vinotuenta |

## Valittu vaihtoehto: VE2A (26.11.2026)

Lasiseinä välipalkin alla (y 1046) J-päädystä päätyyn, välipalkki ylähirtenä, kantamaton karmirunko 90×90 GL, 3 moduulia à n. 1155, liukuovi keskellä (n. 1155 × 2240, ovilehti ulkopuolella), pääty: **liukuvat lasiovet** (4 lehteä, 3 kiskoa, n. 1900 korkeat) lattian päällä pilarien ulkopuolella välipalkista takanurkkaan, yläkisko ylätukeen 48×98 C24 (alapinta +2.008, pilarien ulkopinnassa), ylätuen yläpuolella **umpilaudoitettu päätykolmio** (11.12., ennen kiinteä lasi), edessä avoin katos, pituuspalkki lasiseinän alle. Terassin runko ja kansi katkaistaan lasiseinän sisäpuolelta, kansilaudoitus suoraan betonin päälle (+0.028, sama kuin lattia, laudat yhtenäiset J-päädystä).

VE1 (lasitettu etusivu pilarilinjassa) ja VE2B (terassi säilyy, korotettu taso) poistettiin 26.11.: tiedostot poistettu, aiemmat versiot gitin historiassa (commit `b612a3c`), ja skriptit tukevat niitä yhä (`build_kesakeittio.py --ve 1|2B`, `statiikka.mitoita("VE1", ...)`). VE1:n 3D-artifact poistettu 26.11.

## Tuotokset

- DXF-arkit A3 1:50 (mallitila = arkki): `kesakeittio_VE2/kesakeittio_VE2A_*`: arkki1 kattorakenne + rakennetyypit, arkki2 lattiarunko + päätyjulkisivu, arkki3 etu- ja takajulkisivu, arkki4 perustussuunnitelma + detaljit 1:20; esikatselu-PNG:t. `build_kesakeittio.py` tuo arkille 4 kuormat `statiikka.py`:stä (ajo n. 1 min).
- 3D-malli (Claude-artifact, yksityinen): VE2A https://claude.ai/artifact/7fvkAaNTGkazSKr4kwMDiv (tiedosto `kesakeittio_VE2/kesakeittio_VE2A_3d.html`, julkaistaan `url`-parametrilla samaan linkkiin). Lähde `skriptit/kesakeittio_3d_pohja.html`; julkaisu uudelleen samaan linkkiin muutosten jälkeen.
- Generointi: `python skriptit/build_kesakeittio.py` (oletus VE2A) ja `python skriptit/build_kesakeittio_3d.py`. Liitosdetaljit `python skriptit/build_detaljit.py` (arkit 5–7). Detaljit sijoitetaan soluihin funktiolla `place()` (otsikko solun yläreunaan, kuva ja viittaukset alle keskitettynä; skripti pysähtyy, jos detalji ei mahdu soluunsa – 12.12.). Esikatselukuvat `python skriptit/esikatselu.py [suodatin]` (ezdxf drawing + matplotlib, A3 150 dpi).
- Rakennesuunnitelma: ks. alla.
- Vanhentuneet: `vanhat/` (fotomontaasi ja luonnos kuvaavat vanhaa avointa, pidempää rakennetta).

## Rakennesuunnitelma (aloitettu 24.11.2026)

`rakennesuunnitelma/`: `rakenneselostus.md` + `statiikkalaskelma.md` (VE2A). Generointi `python skriptit/statiikka.py` (~40 s). Lähtötiedot, joita ei tunneta, ovat skriptin `OLETUKSET`-sanakirjassa (varovaiset arvot, merkitty OLETUS); tietojen tarkennuttua muutetaan arvot ja ajetaan uudelleen. Geometria kopioitu `build_kesakeittio.py`:stä – muutokset päivitettävä molempiin.

Lähtötiedot: s_k **2,5 kN/m² Äänekoski** (11.12., SFS-EN 1991-1-3 NA:n kartta; ennen oletus 2,75; katolla 2,0), K_FI 1,0, tuuli v_b 21 m/s maastoluokka I (q_p 0,60), nosto c_p,net −1,2 / räystäät −1,8, lattia q 2,5 kN/m² + Q 2,0 kN, XPS σ_Rd 90 kPa, **hirsi 150 mm, kannakkeiden kohdalla hirttä** (11.12.). Laskenta: jatkuvat palkit FEM:llä ja kenttäkuormitusyhdistelmillä (vasat jatkuvia räystäältä harjalle → välipalkki saa n. 1,25 × kuorman).

Tulokset:
- **Väli- ja harjapalkit muutettu GL30c 90×225:ksi** (24.11., käyttäjän valinta vertailun jälkeen): taivutus 54 %, taipuma 82 %. Alkuperäinen 2×48×198 ei riittänyt (106 % / 133 %). Päivitetty DXF-arkit, esikatselut, 3D-mallit (julkaistu samoihin linkkeihin) ja laskelma. Lasiseinän yläliitokseen liikevara ≥ 15 mm.
- **Kansilauta 28×120, poikkipalkit k500 pidetään** (käyttäjän valinta 24.11.): yhden laudan pistekuormatarkistus 135 %, kirjattu poikkeamaksi (terassikäytäntö). Hyväksytty (suunnittelija 12.12.); vaihtoehtona k350 / 28×145 k400 / 34×120 k500 (+6 mm).
- Muut riittävät: vasat 50 % (räystäsulokkeen taipuma 93 % mitoittaa; katto riittää s_k ≤ 3,0), reunapalkit ≤ 86 % (etu, jako 1374), pilarit ≤ 24 %, tuulisiteet/vetotangot 25 %, takaseinän levyjäykistys 38 %, kannake 4 × M16 8.8 läpipultti hirteen (ks. liitosten mitoitus alla).
- **Perustussuunnitelma tehty 26.11., muutettu samana päivänä:** pohja on jo tehty routaeristetyksi sorapatjaksi (sora + Finnfoam XPS 100 + murske 0/32 150, murskepinta n. −0,300, mitattu 11.12. −0,220) – syviä perustuksia ei voi tehdä. Ratkaisu: pilarit U-muotoisella teräsbetonisella anturapalkilla 400×270 (−0,400…−0,130; murske poistetaan palkin kohdalta 100 mm, 50 mm jää, kalvo alle; 2+2 T12, T8 k300), yht. n. 12,0 m (etu-, pääty- ja takalinja); etu- ja takalinjan pituuspalkit palkin päällä bitumikermin varassa. Lattian välituet harkoilla 400×400×150 murskeen päällä (nyt 15 kpl). Palkin paino vastustaa nostoa (KA 66 %), vetotankojen voimat kumoutuvat päätypalkissa; XPS:n puristus (Finnfoam F-300, σ_Rd 90 kPa). Arkki 4: sijainti 1:50, detaljit AP ja H 1:20; myös arkki 2 ja 3D-mallit päivitetty. Sorapatja ja routaeriste ulottuvat riittävän kauas rakennuksesta (käyttäjän tieto 26.11.). Eriste on F-300 (käyttäjän tieto 26.11.). Etulinjan pään ongelma ratkaistu siirtämällä 1. etupilaria 150 mm (`FRONT_IN`): ankkureille jää ~200 mm betonia palkin päähän, palkin pää 10 mm irti laatasta. Ruodejako riippuu valokatteesta (taulukko laskelmassa).

- **Päätypilarit siirretty 150 mm sisemmäs (26.11.)** päädyn liukuovia varten: alakisko lattialle pilarien ulkopuolelle (3-kiskoinen järjestelmä n. 100–120 mm + kiinnitysvara; käyttäjän arvio 100 mm). Siirto on parametri `GABLE_IN` skripteissä `build_kesakeittio.py`, `statiikka.py` ja `kesakeittio_3d_pohja.html` – tarkistetaan, kun ovituote valitaan. Vaikutukset: pilarijaot 966 / 1449 (etu myöhemmin 1374), palkkien jänne lyheni ja päätyuloke kasvoi 660:een (välipalkki 50 % / 72 %), reunapalkit ≤ 86 %, lasiseinän moduulit 1155, ylätuki 48×98 tuulelle 18 % / taipuma 42 %, anturapalkki 11,7 m, päätypalkin ulkoreuna lattian reunan alla.

- **Perustukset reunojen tasoon (26.11.)**: anturapalkista tehtiin T-poikkileikkaus, jotta mikään näkyvä osa ei tule lattian reunan yli. Jalka 600×100 suoraan XPS:n päällä (−0,370…−0,270 mitatulla murskepinnalla, murske poistetaan, kalvo väliin, 50 mm mursketta päälle → ei näy), keskeisesti pilarilinjan alla; näkyvä varsi 220×140 (−0,270…−0,130; ennen mittausta 220×220) keskellä etu- ja päätylinjalla, takalinjalla takaseinän ulkopinnan tasossa (pilarin ankkurit palkin suuntaisesti). Harkot 400×400×100 upotettuina eristeen päälle murskeen alle + säädettävät teräsjalat pituuspalkkeihin. Käyttöasteet (11.12.): pohjapaine 38 %, nosto 79 %, paikallinen nosto 61 %, pituustaivutus 30 %, jalan poikittainen taivutus 20 %, harkko 39 %. Parametrit `statiikka.py` OLETUKSET (`b_jalka`, `h_jalka`, `b_varsi`, `h_varsi`, `B_harkko`).

- **Etuosa muutettu (26.11.)**: terassin uloke etuseinän edestä poistettu, uusi lattia alkaa seinälinjasta ja etureuna siirtyi 670 mm taaksepäin (y −1360 → −690). Etumainen pituuspalkki y −642 (12.12. yksinkertaisena y −666), sen takana palkki etuseinän linjassa kiinnitettynä laatan reunaan (K5). Lattian harkkoja 15 kpl. Keittiön etuosa (avoin katos) kapeni samalla; katon räystäs y −600 on nyt lähes lattian reunan kohdalla.

- **Liitosdetaljit tehty 26.11.** (`build_detaljit.py`, mallitila A3 1:10, voimat `statiikka.py`:stä): arkki 5 K1 palkin kannake hirsipäätyyn (sivuleikkaus ja näkymä 1:5; taustalevy 200×310×10, hylly 110×110×8, sivulevyt 6, 4 × M16 8.8 hirren läpi kahteen kerrokseen, 2 × M12 palkin läpi; KA 22 %) ja K3 pilarihattu (pohjalevy 130×130×8, 2+2 × M12); arkki 6 reunapalkki pilarin päällä ja vasan liitos (lintulovi 30, kattotuoliankkurit), vasat harjapalkin päällä (naulalevyt), K4 pilarikenkä anturapalkkiin (pohja ja leikkaus 1:5, 2 × M12 kemiallinen ankkuri palkin suuntaisesti, reunaetäisyys 57); arkki 7 K5 pituuspalkki laatan reunaan (L100×100×8), vetotangon pää, lasiseinän yläliitos (U-profiili, liikevara 15), päädyn ylätuki ja liukuovikiskot, tuuliside ja 1. vasan välikappale. Arkkien kokonaismäärä 7 (nimiöt 1/7 …). Luonnostasoisia: tuotevalinnat (kattotuoliankkuri, pilarikenkä, kemiallinen ankkuri, ovijärjestelmä) tarkennetaan.

- **Mitatut lähtötiedot (11.12.2026)** ja niiden vaikutus:
  - Terassilaatan ulkonema päätyseinästä 840 ja leveys 1740 → `SLAB_X1` 6305, `TSLAB_Y1` 1675 (ennen 6302 / 1600); 1. etupilari x 6512.
  - Maanpinta (murske) −0,220 laatan pinnasta (ennen arvio −0,300) → `z_murske` −220; eristeen pinta −0,370, anturapalkin varsi madaltui 220 → 140 (`h_varsi` johdetaan nyt murskepinnasta), palkin paino pieneni → nosto 66 → 79 %; harkon yläpinta −0,270.
  - Terassin kansi (runko + lauta) 122 → kuisti/terassi +0.122 (`TER_Z`), askelma lattialle 94.
  - Kuistin pituussuuntaisen hirren alapinta 1970 terassin pinnasta → +2.092 (keittiön reunapalkin alapinta +2.008 on 84 mm alempana).
  - Nykyisen päätyräystään alapinta 2170 terassin pinnasta → +2.292. Mallissa nykyisen katon alapinta etuseinän linjassa (y −65) +2.273, keittiökaton yläpinta samassa kohdassa +2.233 → rako n. 59 mm (suunniteltu 40), jos mittauskohta oli etuseinän linjassa. Ei muutettu kattokorkoja; räystään korko etunurkasta jätetään mittaamatta – liittymä säädetään työmaalla (12.12.).
  - Detaljien tasomerkinnät porrastetaan nyt automaattisesti (`levels()`), arkki 4 detaljit siirretty oikealle.

- **Päätykolmio umpilaudoitettu (11.12.2026)**: ylätuen 48×98 yläpuolella koko leveydeltä (reunapalkista reunapalkkiin, palkit läpi): runko 48×98 C24 k600 lappeellaan pilarien ulkopinnan tasossa, vaakasuorat naulausrimat 22×100 k600 (alin ylätuen kyljessä), peiterimalaudoitus, vesipelti yläkiskon päälle; ylätuki jatkettu etummaiseen (avoimeen) väliin. **Ei vaneria** (käyttäjän valinta 11.12.): vanerillakin kolmion kehävaikutus olisi vain n. 12 % vetotankojen jäykkyydestä, ja päädyn vaakavoima kulkee perustukselle ylätuen alapuolella liukuovien kohdalla → vetotangot säilyvät, kolmiota ei lasketa jäykistykseen; x-suuntaan ei vaikutusta. Kokonaispaksuus 92 → ulkopinta n. 58 mm lattian reunan sisäpuolella. Tolppien tuulijännitys 1,5 MPa. Sisäpuolelta näkyvät runko, rimat ja laudan tausta; tarvittaessa hyönteisverkko rimaväleihin. Päivitetty arkki 1 (selitys), arkki 2 (päätyjulkisivu), detalji 7.4, 3D-malli ja laskelma (kohdat 6c ja 7).

- **Liitokset mitoitettu (11.12.2026)**, `statiikka.py` kohta 8 (+ K5 kohdassa 9), EN 1995-1-1 Johansen ja yksinkertaistettu EN 1992-4; käyttöasteet näkyvät detaljiarkeilla (`T["liitokset"]`):
  - K1 kannake: 4 × M16 hirteen leikkaus + veto epäkeskisyydestä 6 % (yhteisvaikutus), palkin M12 7 %, hitsit 4 %. Laskelma vastasi aiemmin 2 pulttia, piirustus 4 – nyt yhtenäinen.
  - K2 kattotuoliankkuri 4 + 4 naulaa 45 %; K3 pilarihattu: tukipaine 25 %, nosto 8 %, reunapalkin M10 42 %.
  - K4 kemialliset ankkurit (kulmapilari, c 57/55, τ_Rk,cr 7 MPa **oletus**): kartio 48 %, sidos 68 %, reuna 31 %, yhteis 74 %; pilarin M12 24 %.
  - Vetotangon pää 44 %, ylätuen ruuvit 19 %, välikappaleen kulmalevy 65 %, K5 betoniruuvit 55 % (tuotearvot N_Rd 3,0 / V_Rd 4,0 kN **oletus**), kulmateräs 31 %.
  - **Korjattu detaljeihin**: vetotangon pää 2 × ruuvi 10×100 (n. 140 %, ei riittänyt) → 2 × M12 8.8 läpipultti; pilarihatun ja pilarikengän M12-pultit ≥ 90 mm pilarin päästä (EC5 a3,t ≥ 84; olivat 34–75); K1:n palkkipultit 90 mm palkin päästä (sivulevyt 130×150×6), 50 mm alapinnasta.
  - Tarkennetaan tuotevalinnan yhteydessä: ankkurin ja betoniruuvin tuotearvot, kattotuoliankkurin nostokestävyys ≥ 1,4 kN.

- **Lähtötiedot ja materiaaliluettelo (11.12.2026)**: kunta Äänekoski → s_k 2,5 (käyttöasteet laskivat hieman, rakenteita ei kevennetty), hirsi 150 mm ja kannakkeiden kohdalla hirttä (K1 4 %), laattojen paksuus ja kunto kunnossa (käyttäjä). Tiskiallas ja vesipiste takanurkkaan J-päädyn viereen (keittiöstä päätyä kohti katsottuna oikealla; merkitty arkille 2, takaseinään taustapuut, läpiviennit poikkipalkkien väliin, kesäkäyttö ja tyhjennettävä). Alustavat tuotteet: valokate polykarbonaattiprofiililevy (esim. Palram Suntuf), ruoteet 22×100 lappeellaan 7 / lape (jako n. 475, laskelman raja 587), lasiseinä ja päädyn 3-ratainen liukulasiovijärjestelmä alumiinikehyksin, kemiallinen ankkuri esim. Fischer FIS EM Plus / Hilti HIT-RE 500 V4, betoniruuvi esim. Hilti HUS4-H 10 / Fischer FBS II 10. **Puutavara-, kiinnike- ja materiaaliluettelo** `rakennesuunnitelma/materiaaliluettelo.md` + `.csv` generoidaan `build_kesakeittio.py`:n lopussa (`skriptit/luettelo.py`, sama geometria kuin arkeilla; tilauspituudet first-fit-pakkauksella vakiopituuksiin). Luetteloa tehdessä havaittu: päätykolmion tolpille ei ollut yläpään kiinnitystä (päätyseinän kohdalla ei ole vasaa) → lisätty yläjuoksu 48×98 lappeen suuntaan palkkien väliin kulmaraudoin (luettelo ja detalji 7.4). Takaseinän verhoukseen suositeltu koolaus 22×50 (tuuletusrako), ei vielä piirustuksissa.

- **Lähtötiedot ja tarkastus (12.12.2026)**: tontti suojaisessa pohjoiseen avautuvassa lahdessa, pohjoistuuli veden yli → maastoluokka I säilyy (nyt tieto, ei oletus). Harmaavesien käsittely on toteutettu. Räystään korko etunurkassa säädetään työmaalla. Käyttäjä on itse rakennesuunnittelija: laskelmat ja detaljit tarkastettu, rakennuslupaa ei tarvita → "luonnos"- ja lupa-/tarkistusviittaukset poistettu laskelmasta, selostuksesta, arkeista, detaljeista, luettelosta ja 3D:stä. Tarvittaessa tarkennetaan myöhemmin.

## Seuraavat vaiheet

1. Tuotteiden valinta (valokate, lasitus ja liukuovet, ankkurit, betoniruuvit, kattotuoliankkuri) → tuotearvot `statiikka.py`:hin, `GABLE_IN` ovijärjestelmän mukaan, luettelo päivittyy.
2. Tarvittaessa osapiirustukset (kappalemitat, vinot päät) ja takaseinän verhouksen koolaus piirustuksiin.

Avoimet:
1. Valokatteen tuote (ruodejako, paino), lasitus- ja liukuovijärjestelmä (päädyn ovien kiskoleveys → `GABLE_IN`)
2. Talvikäyttö ja lumenpoisto; muut raskaat varusteet (tulisija, pizzauuni, grilli) – ei nyt suunnitteilla

## Huomioita työtavasta

- PowerShell 5.1 ei tue `&&`: push komennolla `git -C "C:\Users\jasuo\OneDrive\Documents\Code\sauna_cad" push`.
- Git commit saa ajaa suoraan pyydettäessä; push vain erikseen pyydettäessä.
- `#`-alkuiset tiedostot ovat LibreCADin varmuuskopioita (.gitignore).
