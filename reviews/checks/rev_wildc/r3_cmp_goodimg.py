# Written with Claude (an AI model). Comparison harness only: my good_image (r2_pseudo.py) vs the repository's
# fibre_laws/goodimg.good_pair_image (run read-only for comparison; not used in any verdict computation).
import sys, random, importlib.util
sys.dont_write_bytecode = True
def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
G = load('../../../history/surface_w_2026-12-08/fibre_laws/goodimg.py', 'goodimg')
src = open('r2_pseudo.py').read().split('got = 0; tried = 0')[0]
src = src.replace("SM = [int(x) for x in sys.argv[1].split(',')]; TMAX = int(sys.argv[2]); PMAX = int(sys.argv[3]); NEED = int(sys.argv[4])", "SM=[5]")
src = src.replace("QMIN = int(sys.argv[5]) if len(sys.argv) > 5 else 17", "QMIN=17")
ns = {}; exec(src, ns)
random.seed(5); diff = 0; n = 0
for _ in range(60):
    r = random.randint(20, 3000); s = random.randint(1, r-1)
    import math
    if math.gcd(r, s) != 1 or (r - s) % 2 == 0: continue
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; e0 = abs(a*b)
    for p in [17, 29, 37, 41, 53, 61, 73, 89, 97, 101]:
        if not G.is_good(r, s, p): continue
        mine = ns['good_image'](s1, s2, a, b, p)
        theirs = G.good_pair_image(r, s, p, G.sqrt_tab(p))
        le = ns['leg'](e0, p)
        th = {((1 if ga == 0 else -1) * le, 1 if fb == 0 else -1) for (ga, fb) in theirs}
        n += 1; diff += (mine != th)
        if mine != th: print("DIFF", r, s, p, mine, th)
print("compared", n, "(tau, p) cases; differences:", diff)
