"""Kesäkeittiön 3D-mallit selaimeen (three.js) pohjasta kesakeittio_3d_pohja.html.

Tuottaa (valittu vaihtoehto VE2A, terassi katkaistu):
  kesakeittio_VE2/kesakeittio_VE2A_3d.html
Mitat samat kuin build_kesakeittio.py:ssä.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(HERE, "kesakeittio_3d_pohja.html")

DIMS = {
    "1": """      <dt>Liukuovi</dt><dd>n. 900 × 1900, etusivu</dd>
      <dt>Takaseinä</dt><dd>umpi</dd>
      <dt>Pääty, etusivu</dt><dd>lasi koko korkeus</dd>""",
    "2": """      <dt>Etureunan pilarit</dt><dd>3 kpl, jako 1374</dd>
      <dt>Lasiseinä</dt><dd>välipalkin alla, y 1046</dd>
      <dt>Liukuovi</dt><dd>n. 1155 × 2240</dd>
      <dt>Pääty</dt><dd>liukuovet 4 kpl, n. 1900</dd>
      <dt>Sisätila</dt><dd>n. 3,9 × 3,2 m</dd>
      <dt>Takaseinä</dt><dd>umpi</dd>""",
}
TERRACE = """<fieldset><legend>Terassi lasiseinän sisäpuolella</legend>
        <label><input type="radio" name="ter" value="cut" id="ter-cut" checked> VE2A: katkaistu, kansi betonin päälle</label>
        <label><input type="radio" name="ter" value="keep" id="ter-keep"> VE2B: säilyy, korotettu taso +0.165</label>
      </fieldset>"""
DESC = {"1": "Lasitettu etusivu, liukuovi etusivulla",
        "2": "Lasiseinä välipalkin linjassa, edessä avoin katos"}

src = open(SRC, encoding="utf-8").read()
# valittu vaihtoehto VE2A: terassi katkaistu, ei terassivalintaa
html = (src.replace("__VE__", "2").replace("__VE_DESC__", DESC["2"]).replace("<!--VE_DIMS-->", DIMS["2"])
        .replace("<!--VE2_TERRACE-->", "").replace("<h1>Kesäkeittiö VE2</h1>", "<h1>Kesäkeittiö VE2A</h1>")
        .replace("<title>Kesäkeittiö VE2 3D</title>", "<title>Kesäkeittiö VE2A 3D</title>"))
out = os.path.join(ROOT, "kesakeittio_VE2", "kesakeittio_VE2A_3d.html")
open(out, "w", encoding="utf-8").write(html)
print("saved", out)
