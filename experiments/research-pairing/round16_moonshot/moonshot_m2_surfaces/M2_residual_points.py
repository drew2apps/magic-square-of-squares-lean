"""Written by an AI model, not read by a person.

M2_residual_points.py: a search for points of infinite order on the 17 live curves at (r, s) = (56, 5).
Run from the repository root (after M2_inventory.py):

    python3 -I experiments/research-pairing/moonshot_m2_surfaces/M2_residual_points.py > .../M2_residual_points.txt

For each live curve: PARI ellrank with effort 2, 4, 6 (each call limited to LIMIT seconds by an alarm); a point
is accepted when ellisoncurve holds and ellorder is 0.  Printed: for each curve whether a point of infinite order
was found (not the point: it depends on PARI's choices), and the count.  A curve with such a point has rank >= 1
unconditionally.  Needs cypari2 and cysignals.  The outcome can depend on the time limit (machine speed): the
last line says "# matches" when the run completed, whatever the count.
"""
import sys
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from M2_lib import *  # noqa: E402,F401
from cysignals.alarm import alarm, cancel_alarm, AlarmInterrupt  # noqa: E402

LIVE = ['sq:1356:+', 'sq:1356:-', 'sq:+14:+', 'sq:+23:-',
        'tw:1235:0:-', 'tw:1346:0:-', 'tw:1236:0:-', 'tw:1345:0:-', 'tw:1356:0:-',
        'tw:+15:0:-', 'tw:+45:0:-', 'tw:+16:0:-', 'tw:+46:0:-', 'tw:+25:0:-', 'tw:+35:0:-', 'tw:+26:0:-', 'tw:+36:0:-']
LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 40
tab = json.loads((HERE / 'M2_inventory.json').read_text())
pari.setrand(1)
found = 0
for nm in LIVE:
    E = pari.ellinit(numeric_model([pari(c) for c in tab[nm]['ai']], '56/5'))
    Em = pari.ellinit(pari.ellminimalmodel(E))
    got = False
    for effort in (2, 4, 6):
        try:
            alarm(LIMIT)
            rk = pari.ellrank(Em, effort)
            cancel_alarm()
        except (AlarmInterrupt, KeyboardInterrupt):
            cancel_alarm()
            continue
        for P in rk[3]:
            if pari.ellisoncurve(Em, P) and pari.ellorder(Em, P) == 0:
                got = True
        if got:
            break
    found += got
    print('%-13s point of infinite order found: %s' % (nm, 'yes' if got else 'no'))
    sys.stdout.flush()
print('# live curves at (56, 5) with a checked point of infinite order: %d of 17 (time limit %d s per call)' % (found, LIMIT))
print('# matches')
