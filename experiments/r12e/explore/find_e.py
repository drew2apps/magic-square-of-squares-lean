# Round 12b, E: finder (PARI's conic search, t11_lib.find_conic); writes ../e_hints.json, which e_theta.py re-checks.
# Written by an AI model, not read by a person.  Run from explore/: python3 find_e.py l3_<..>.json <name> "E'" <class> U|V
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), '..'))
import sys, os, json, time
HERE = os.path.dirname(os.path.abspath(__file__))
import explore_common as X
L = X.L
fn, name, side, dd, PAIR = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5]
C3 = json.load(open(fn)); t0 = time.time()
R = L.analyse3(name, side, C3, dd)
key = '%s|%s' % (name, side) + ('|V' if PAIR == 'V' else '')
h = L.find_conic(R, PAIR, key)
print(key, h, '%.0f s' % (time.time() - t0), flush=True)
if h:
    HF = os.path.join(HERE, '..', 'e_hints.json')
    H = json.load(open(HF)) if os.path.exists(HF) else {}
    H[key] = h; json.dump(H, open(HF, 'w'), indent=1, sort_keys=True)
    R = L.analyse3(name, side, C3, dd, hints=H)
    print('rechecked:', R['pushout'] is not None, R['pushout3'] is not None, '%.0f s' % (time.time() - t0))
