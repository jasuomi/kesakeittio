# Sauna ja kesäkeittiö – tiedostot

Valittu vaihtoehto **VE2A** (26.11.2026): lasiseinä välipalkin linjassa (y 1046), edessä avoin katos, etureunassa 3 pilaria, terassi katkaistu lasiseinän kohdalta. VE1 ja VE2B on poistettu (aiemmat versiot gitin historiassa, koodi tukee niitä edelleen: `--ve 1|2B`).

| Kansio | Sisältö |
|---|---|
| `nykytila/` | Saunan nykytila lupapiirustuksista: `sauna_nykytila_pohja_1-50.dxf`, `sauna_nykytila_julkisivut_1-50.dxf`, `sauna_nykytila_pohja_skannausreferenssi.dxf` (+ `sauna_nykytila_skannausalusta.png`) |
| `kesakeittio_VE2/` | VE2A: arkit 1–4 (A3, 1:50), liitosdetaljit arkit 5–7 (A3, 1:10/1:5), esikatselukuvat, `kesakeittio_VE2A_3d.html` |
| `rakennesuunnitelma/` | `rakenneselostus.md`, `statiikkalaskelma.md`, `materiaaliluettelo.md/.csv` (tarkastettu 12.12.2026; tuotearvot merkitty oletuksiksi) |
| `skriptit/` | `build_nykytila_pohja.py`, `build_nykytila_julkisivut.py`, `build_kesakeittio.py` (oletus VE2A), `build_kesakeittio_3d.py` (pohja `kesakeittio_3d_pohja.html`), `statiikka.py` (rakennesuunnitelman laskelmat), `build_detaljit.py` (liitosdetaljit), `esikatselu.py` (PNG-esikatselut), `photomontage_kesakeittio.py` |
| `vanhat/` | Vanhentuneet luonnokset ja fotomontaasi (avoin, pidempi rakenne) |

Arkit: `arkki1_kattorakenne`, `arkki2_lattiarunko_paaty`, `arkki3_julkisivut`, `arkki4_perustukset` (perustussuunnitelma sorapatjan päälle + detaljit 1:20, mitat ja kuormat `statiikka.py`:stä). Mallitila = A3-arkki 1:50. Liitosdetaljit `arkki5_liitokset_kannake`, `arkki6_liitokset_vasat`, `arkki7_liitokset_lattia_lasit`: mallitila = A3-arkki 1:10.

Kaikki kesäkeittiön tiedostot syntyvät uudelleen komennoilla:

```
python skriptit/build_kesakeittio.py
python skriptit/build_kesakeittio_3d.py
python skriptit/statiikka.py
python skriptit/build_detaljit.py
python skriptit/esikatselu.py
```

`#`-alkuiset tiedostot ovat LibreCADin automaattisia varmuuskopioita.
