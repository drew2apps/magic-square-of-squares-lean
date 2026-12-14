# Written with Claude (an AI model). Tier D. Try harder to find generators for case-(c) fibre-classes whose ellrank
# bounds are (1,1) but no point was found at effort 1: ellrank at higher effort, then ellheegner (time-boxed).
import sys, json, time, signal
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
rows = [json.loads(l) for l in open('mw_results.jsonl')]
todo = sorted({o['n0'] for o in rows if o['tag'] == 'case_c' and o.get('rank') == [1, 1] and o.get('ngens') == 0})
print('todo', len(todo), todo[:10], flush=True)
class TO(Exception): pass
def h(sig, frm): raise TO()
signal.signal(signal.SIGALRM, h)
out = {}
for n0 in todo[:int(sys.argv[1])]:
    E = pari.ellinit([0, 0, 0, -n0*n0, 0])
    res = None; t0 = time.time()
    for eff in (6, 10):
        signal.alarm(int(sys.argv[2]))
        try:
            R = pari.ellrank(E, eff); signal.alarm(0)
            if len(R[3]) > 0: res = ('ellrank', eff, str(R[3])); break
        except TO: res = ('timeout ellrank', eff); break
        except Exception as ex: signal.alarm(0); res = ('err', repr(ex)[:100]); break
    print(n0, res, '%.0fs' % (time.time() - t0), flush=True)
    out[n0] = res
json.dump(out, open('gen_hunt.json', 'w'))
