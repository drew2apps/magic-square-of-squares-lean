# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# Undecided K1 fibres: the odd twists of the R6 quadruple with ellrank effort 2 (PARI), 40 s per curve.
# Written with Claude (an AI model), agent RANKSTONES. Tier D.
import sys, json, time, signal
sys.path.insert(0, 'inputs')
from cf46 import curves, pari
class TO(Exception): pass
def h(a, b): raise TO()
signal.signal(signal.SIGALRM, h)
rows = [json.loads(l) for l in open('k1_quad.jsonl')]
und = []
for d in rows:
    o = d['o']; odd = [k for k, v in o.items() if v['w'] == -1]
    if not any(o[k]['hi'] <= o[k]['mu'] - 1 for k in odd): und.append((d['r'], d['s'], odd, o))
t0 = time.time(); out = open('k1_redo.jsonl', 'a')
for r, s, odd, o in und:
    if time.time() - t0 > float(sys.argv[1]): break
    C = curves(r, s); res = {}
    for k in odd:
        key = ('M4a' if k.startswith('M4a') else 'M6', 1 if k.endswith('+') else -1)
        E = pari.ellinit(pari.ellminimalmodel(C[key])); signal.alarm(40)
        try: rk = pari.ellrank(E, 2); res[k] = [int(rk[0]), int(rk[1]), o[k]['mu']]
        except TO: res[k] = 'timeout'
        finally: signal.alarm(0)
    out.write(json.dumps(dict(r=r, s=s, res=res)) + '\n'); out.flush()
