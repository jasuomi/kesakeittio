# Kesäkeittiö – projektin tila

Päivitetty 26.11.2026. Tiedostorakenne: ks. `LUEMINUT.md`. GitHub: yksityinen repo `jasuomi/kesakeittio`, viimeisin commit `b612a3c` (pushaus käyttäjällä).

## Kohde

Kesäkeittiö olemassa olevan hirsisaunan (valmistunut 1990) päätyyn J. Pohjana lupapiirustukset (`../Leimatut rakennuslupapiirustukset.pdf`, sivut 15–17), uudelleenpiirretty `nykytila/`-kansioon.

**Koordinaatit** (kaikissa skripteissä): origo linjojen G/B leikkauksessa, x = rakennuksen pituussuunta (G=0, H=2400, J=5400), y = poikittain (B=0 etuseinä, E=4200 takaseinä). Korot: 0.000 = alimman hirren alapinta = pohjalaatan yläpinta. Nykyinen katto 22,5°, harja N+3.300 linjalla y=2100, räystäät y=−600 / 4800, päädyn räystäs x=6000; kuistin katon jatke x 6000–6410 säilyy. Terassi +0.165, terassilaatta x ≤ 6302, y ≤ 1600 (sen takana laatta päättyy seinälinjaan J, x=5465).

## Sovitut ratkaisut (VE2A)

| Osa | Ratkaisu |
|---|---|
| Pituus | 4000 päätyseinän J ulkopinnasta (x 5465 → 9465) |
| Leveys | laatan takareuna y=4265 → etureuna y=−690 (4955; etulattia 625 = 5 lautaa etuseinän ulkopinnasta y=−65, muutettu 26.11.) |
| Etulattia | terassin uloke etuseinän edestä (670) ja etuportaat puretaan (26.11.); lattia +0.028 alkaa seinälinjasta, 5 × (120 + 5) = 625 koko pituudelta, alkaa x=2430; kuisti (sisäsyvennys) ja J-päädyn terassiosa jäävät +0.165 → askelma 137 seinälinjassa |
| Lattia | kansilauta 28×120 kyll. pituussuuntaan, yläpinta **+0.028**; runko yläpinta **±0.000 = laatan yläpinta** (korjattu 14.11.) |
| Lattiarunko | pituuspalkit 2×48×123 (6 linjaa: etulattian etureuna y −642 + pilarilinjat y −8/1046/2100/3154/4208 (26.11.), katkaistaan pilarin kohdalla; kiinnitys laatan reunaan: terassin kohdalla laatan päätyyn x=6302, sen takana seinälinjaan J), poikkipalkit 48×123 k500 väliin palkkikengillä, reunapalkki terassilaatan takareunaan, perustukset: T-anturapalkki (pilarilinjat) + upotetut harkot 400×400×100 ja säädettävät teräsjalat, ks. alla |
| Pilarit | liimapuu 115×115, takareunassa 4 (jako 966), etureunassa 3 (jako 1374, 1. pilari x 6510 eli 150 mm sisempänä terassilaatan päädystä, 26.11.), päädyssä 5 (jako 1054); **päätypilarien ulkopinta 150 mm lattian reunasta sisään** (26.11., `GABLE_IN`), pilarilinja x = 9257,5 |
| Katto | 22,5°, harja nykyisen linjassa, yläpinta +3.130 (40 mm nykyisen katon alapinnan alla), räystäs +2.012, päätyräystäs 500; valokate, ruoteet 25×50 tai 22×100, vasat 48×98 k900 |
| Palkit | väli- ja harjapalkit **liimapuu GL30c 90×225** (valittu 24.11., ennen 2×48×198 C24; jänne 3,79 m, uloke päätyyn 660, kiinnitys hirsipäätyyn teräskannakkeilla, välipalkin alapinta +2.342), reunapalkit C24 48×123 (alapinta +2.008, vapaa korkeus lattiasta 1980) |
| Takaseinä | umpi koko korkeudelta rakennuksen seinään asti, rankarunko 48×98 k600 + havuvaneri 12 mm + ulkoverhous |
| Jäykistys | kattotason X-tuulisiteet 40×2 molempiin lappeisiin; kannakkeet hirsipäätyyn myös veto/puristus/sivuttaisvoimalle; 1. vasa välikappaleilla hirsien päihin (y 1350, 2850); takareunapalkki nurkkalevyllä E/J-nurkkaan; päädyn uloimmissa väleissä vetotangot ø12 ristiin; nostoankkuroinnit; väliaikainen vinotuenta |

## Valittu vaihtoehto: VE2A (26.11.2026)

Lasiseinä välipalkin alla (y 1046) J-päädystä päätyyn, välipalkki ylähirtenä, kantamaton karmirunko 90×90 GL, 3 moduulia à n. 1155, liukuovi keskellä (n. 1155 × 2240, ovilehti ulkopuolella), pääty: **liukuvat lasiovet** (4 lehteä, 3 kiskoa, n. 1900 korkeat) lattian päällä pilarien ulkopuolella välipalkista takanurkkaan, yläkisko ylätukeen 48×98 C24 (alapinta +2.008, pilarien ulkopinnassa), kiinteä lasi ylätuen yläpuolella, edessä avoin katos, pituuspalkki lasiseinän alle. Terassin runko ja kansi katkaistaan lasiseinän sisäpuolelta, kansilaudoitus suoraan betonin päälle (+0.028, sama kuin lattia, laudat yhtenäiset J-päädystä).

VE1 (lasitettu etusivu pilarilinjassa) ja VE2B (terassi säilyy, korotettu taso) poistettiin 26.11.: tiedostot poistettu, aiemmat versiot gitin historiassa (commit `b612a3c`), ja skriptit tukevat niitä yhä (`build_kesakeittio.py --ve 1|2B`, `statiikka.mitoita("VE1", ...)`). VE1:n 3D-artifact poistettu 26.11.

## Tuotokset

- DXF-arkit A3 1:50 (mallitila = arkki): `kesakeittio_VE2/kesakeittio_VE2A_*`: arkki1 kattorakenne + rakennetyypit, arkki2 lattiarunko + päätyjulkisivu, arkki3 etu- ja takajulkisivu, arkki4 perustussuunnitelma + detaljit 1:20; esikatselu-PNG:t. `build_kesakeittio.py` tuo arkille 4 kuormat `statiikka.py`:stä (ajo n. 1 min).
- 3D-malli (Claude-artifact, yksityinen): VE2A https://claude.ai/artifact/7fvkAaNTGkazSKr4kwMDiv (tiedosto `kesakeittio_VE2/kesakeittio_VE2A_3d.html`, julkaistaan `url`-parametrilla samaan linkkiin). Lähde `skriptit/kesakeittio_3d_pohja.html`; julkaisu uudelleen samaan linkkiin muutosten jälkeen.
- Generointi: `python skriptit/build_kesakeittio.py` (oletus VE2A) ja `python skriptit/build_kesakeittio_3d.py`. Esikatselukuvat renderöity ezdxf drawing -lisäosalla + matplotlib (ei repossa; valkoinen tausta, oletusvärit, A3 150 dpi).
- Rakennesuunnitelma: ks. alla.
- Vanhentuneet: `vanhat/` (fotomontaasi ja luonnos kuvaavat vanhaa avointa, pidempää rakennetta).

## Rakennesuunnitelma (aloitettu 24.11.2026)

`rakennesuunnitelma/`: `rakenneselostus.md` + `statiikkalaskelma.md` (VE2A). Generointi `python skriptit/statiikka.py` (~40 s). Lähtötiedot, joita ei tunneta, ovat skriptin `OLETUKSET`-sanakirjassa (varovaiset arvot, merkitty OLETUS); tietojen tarkennuttua muutetaan arvot ja ajetaan uudelleen. Geometria kopioitu `build_kesakeittio.py`:stä – muutokset päivitettävä molempiin.

Oletukset: s_k 2,75 kN/m² (katolla 2,2), K_FI 1,0, tuuli v_b 21 m/s maastoluokka I (q_p 0,60), nosto c_p,net −1,2 / räystäät −1,8, lattia q 2,5 kN/m² + Q 2,0 kN, XPS σ_Rd 90 kPa, hirsi t 130 mm. Laskenta: jatkuvat palkit FEM:llä ja kenttäkuormitusyhdistelmillä (vasat jatkuvia räystäältä harjalle → välipalkki saa n. 1,25 × kuorman).

Tulokset:
- **Väli- ja harjapalkit muutettu GL30c 90×225:ksi** (24.11., käyttäjän valinta vertailun jälkeen): taivutus 54 %, taipuma 82 %. Alkuperäinen 2×48×198 ei riittänyt (106 % / 133 %). Päivitetty DXF-arkit, esikatselut, 3D-mallit (julkaistu samoihin linkkeihin) ja laskelma. Lasiseinän yläliitokseen liikevara ≥ 15 mm.
- **Kansilauta 28×120, poikkipalkit k500 pidetään** (käyttäjän valinta 24.11.): yhden laudan pistekuormatarkistus 135 %, kirjattu poikkeamaksi (terassikäytäntö). Rakennesuunnittelija hyväksyy tai vaihtoehtona k350 / 28×145 k400 / 34×120 k500 (+6 mm).
- Muut riittävät: vasat 50 % (räystäsulokkeen taipuma 93 % mitoittaa; katto riittää s_k ≤ 3,0), reunapalkit ≤ 86 % (etu, jako 1374), pilarit ≤ 24 %, tuulisiteet/vetotangot 25 %, takaseinän levyjäykistys 38 %, kannake 2 × M16 8.8 läpipultti hirteen.
- **Perustussuunnitelma tehty 26.11., muutettu samana päivänä:** pohja on jo tehty routaeristetyksi sorapatjaksi (sora + Finnfoam XPS 100 + murske 0/32 150, murskepinta n. −0,300) – syviä perustuksia ei voi tehdä. Ratkaisu: pilarit U-muotoisella teräsbetonisella anturapalkilla 400×270 (−0,400…−0,130; murske poistetaan palkin kohdalta 100 mm, 50 mm jää, kalvo alle; 2+2 T12, T8 k300), yht. n. 12,0 m (etu-, pääty- ja takalinja); etu- ja takalinjan pituuspalkit palkin päällä bitumikermin varassa. Lattian välituet harkoilla 400×400×150 murskeen päällä (nyt 15 kpl). Palkin paino vastustaa nostoa (KA 66 %), vetotankojen voimat kumoutuvat päätypalkissa; XPS:n puristus (Finnfoam F-300, σ_Rd 90 kPa). Arkki 4: sijainti 1:50, detaljit AP ja H 1:20; myös arkki 2 ja 3D-mallit päivitetty. Sorapatja ja routaeriste ulottuvat riittävän kauas rakennuksesta (käyttäjän tieto 26.11.). Eriste on F-300 (käyttäjän tieto 26.11.). Etulinjan pään ongelma ratkaistu siirtämällä 1. etupilaria 150 mm (`FRONT_IN`): ankkureille jää ~200 mm betonia palkin päähän, palkin pää 10 mm irti laatasta. Ruodejako riippuu valokatteesta (taulukko laskelmassa).

- **Päätypilarit siirretty 150 mm sisemmäs (26.11.)** päädyn liukuovia varten: alakisko lattialle pilarien ulkopuolelle (3-kiskoinen järjestelmä n. 100–120 mm + kiinnitysvara; käyttäjän arvio 100 mm). Siirto on parametri `GABLE_IN` skripteissä `build_kesakeittio.py`, `statiikka.py` ja `kesakeittio_3d_pohja.html` – tarkistetaan, kun ovituote valitaan. Vaikutukset: pilarijaot 966 / 1449 (etu myöhemmin 1374), palkkien jänne lyheni ja päätyuloke kasvoi 660:een (välipalkki 50 % / 72 %), reunapalkit ≤ 86 %, lasiseinän moduulit 1155, ylätuki 48×98 tuulelle 18 % / taipuma 42 %, anturapalkki 11,7 m, päätypalkin ulkoreuna lattian reunan alla.

- **Perustukset reunojen tasoon (26.11.)**: anturapalkista tehtiin T-poikkileikkaus, jotta mikään näkyvä osa ei tule lattian reunan yli. Jalka 600×100 suoraan XPS:n päällä (−0,450…−0,350, murske poistetaan, kalvo väliin, 50 mm mursketta päälle → ei näy), keskeisesti pilarilinjan alla; näkyvä varsi 220×220 (−0,350…−0,130) keskellä etu- ja päätylinjalla, takalinjalla takaseinän ulkopinnan tasossa (pilarin ankkurit palkin suuntaisesti). Harkot 400×400×100 upotettuina eristeen päälle murskeen alle + säädettävät teräsjalat pituuspalkkeihin. Käyttöasteet: pohjapaine 40 %, nosto 66 %, jalan poikittainen taivutus 21 %, harkko 43 %. Parametrit `statiikka.py` OLETUKSET (`b_jalka`, `h_jalka`, `b_varsi`, `h_varsi`, `B_harkko`).

- **Etuosa muutettu (26.11.)**: terassin uloke etuseinän edestä poistettu, uusi lattia alkaa seinälinjasta ja etureuna siirtyi 670 mm taaksepäin (y −1360 → −690). Etumainen pituuspalkki y −642, sen takana palkki etuseinän linjassa kiinnitettynä laatan reunaan (K5). Lattian harkkoja 15 kpl. Keittiön etuosa (avoin katos) kapeni samalla; katon räystäs y −600 on nyt lähes lattian reunan kohdalla.

## Seuraavat vaiheet

1. Lähtötietojen tarkennus → `statiikka.py` ja piirustukset uudelleen.
2. Runkopiirustukset, liitosdetaljit 1:5–1:10 (K1 kannake hirsipäätyyn, K2 vasa-palkki, K3 palkki-pilari, K4 pilarikenkä, K5 lattiapalkki laattaan, vetotangot, tuulisiteet), puutavara- ja kiinnikeluettelo.
3. Lupaa varten pätevän rakennesuunnittelijan tarkistus ja hyväksyntä.

Puuttuvat lähtötiedot (tarkennetaan myöhemmin; laskelma tehty oletuksilla):
1. Kunta/sijainti (lumikuorma, tuuli, pakkasmäärä), ympäristön suojaisuus
2. Maaperä (sora/hiekka/moreeni/savi/kallio), pohjavesi
3. Mitattuna: pohjalaatan ja terassilaatan paksuus, reunan korkeus maasta, reuna-anturat ja routaeristys, kunto; **hirsipäädyn J rakenne (onko kannakkeiden kohdalla hirttä vai kevyt päätykolmio), hirren paksuus**, kunto ja korot kannakkeiden kohdalla; nykyisen katon alapinnan korko ja räystäs (valokuvan perusteella poikkeavat hieman lupapiirustuksista)
4. Valokatteen tuote (ruodejako, paino), lasitus- ja liukuovijärjestelmä (päädyn ovien kiskoleveys → `GABLE_IN`)
5. (selvitetty 26.11.: eriste Finnfoam F-300, sorapatja ja eriste ulottuvat riittävän kauas)
6. Raskaat varusteet (tulisija, pizzauuni, grilli, vesipiste), talvikäyttö ja lumenpoisto
7. Rakennuslupatilanne ja vaatiiko kunta nimetyn rakennesuunnittelijan

## Huomioita työtavasta

- PowerShell 5.1 ei tue `&&`: push komennolla `git -C "C:\Users\jasuo\OneDrive\Documents\Code\sauna_cad" push`.
- Claude Coden automaattinen lupatarkistus on estänyt `git push` -komennon; käyttäjä pushaa itse tai lisää sallintasäännön `Bash(git push:*)`.
- `#`-alkuiset tiedostot ovat LibreCADin varmuuskopioita (.gitignore).
