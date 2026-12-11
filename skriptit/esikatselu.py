"""Esikatselukuvat (PNG, A3 150 dpi, valkoinen tausta) kaikista kesäkeittiön DXF-arkeista.

python skriptit/esikatselu.py            -> kaikki arkit
python skriptit/esikatselu.py arkki4     -> vain tiedostot, joiden nimessä on 'arkki4'
"""
import glob
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import ezdxf  # noqa: E402
from ezdxf.addons.drawing import RenderContext, Frontend  # noqa: E402
from ezdxf.addons.drawing.matplotlib import MatplotlibBackend  # noqa: E402
from ezdxf.addons.drawing.config import Configuration, BackgroundPolicy  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
suodatin = sys.argv[1] if len(sys.argv) > 1 else ""
for f in sorted(glob.glob(os.path.join(ROOT, "kesakeittio_VE*", "kesakeittio_VE*_arkki*_1-*.dxf"))):
    if suodatin not in os.path.basename(f):
        continue
    doc = ezdxf.readfile(f)
    fig = plt.figure(figsize=(16.54, 11.69))
    ax = fig.add_axes([0, 0, 1, 1])
    cfg = Configuration(background_policy=BackgroundPolicy.WHITE)
    Frontend(RenderContext(doc), MatplotlibBackend(ax), config=cfg).draw_layout(doc.modelspace(), finalize=True)
    out = f[:-4] + "_esikatselu.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print("saved", out)
