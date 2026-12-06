# Written by an AI model (ms), not read by a person.
# Rigorous lower bounds for mu(E) including Q-isogenies between the five quotient classes (PARI ellisomat: E' is in the
# isogeny class of E iff its minimal model is one of the class's minimal models), and the Demjanenko-Manin test
# rank_upper(E) < mu_lower(E) with the rank bounds of item10 (PARI ellrank: lower = points found, upper = 2-descent).
import ast, cypari2
pari = cypari2.Pari(); pari.allocatemem(800*10**6)
def forms(m, n):
    t = pari('t')
    return {'0': m*m + n*n*t*t, '8': n*n + m*m*t*t, 'L': (m+n)**2*(t-1)**2 + (m-n)**2*(t+1)**2,
            'U': (m-n)**2*(t-1)**2 + (m+n)**2*(t+1)**2, '4': 2*(m*m+n*n)*(t*t+1)}
REP = {'08': ['08'], 'LU': ['LU'], '04': ['04', '84'], 'L4': ['L4', 'U4'], '0L': ['0L', '0U', '8L', '8U']}
def minmodel(E): 
    M = pari.ellminimalmodel(E); return tuple(int(M[k]) for k in range(5))
def classes(m, n):
    F = forms(m, n); cls = {}
    for key in REP:
        E = pari.ellinit(pari.ellfromeqn(pari("y")**2 - F[key[0]]*F[key[1]])); E = pari.ellinit(pari.ellminimalmodel(E))
        L = pari.ellisomat(E)[0]
        cls[key] = (minmodel(E), {minmodel(pari.ellinit(c[0])) for c in L})
    return cls
def parse(fn):
    out = {}
    for l in open(fn):
        if '{' not in l: continue
        i = l.index('('); j = l.index(')')
        m, n = map(int, l[i+1:j].split(','))
        out[(m, n)] = ast.literal_eval(l[l.index('{'):].strip())
    return out
R = {}
R.update(parse(str(__import__('pathlib').Path(__file__).resolve().parents[1] / 'item10' / 'quot_open.out')))
pyth = {}
for l in open(__import__('pathlib').Path(__file__).resolve().parents[1] / 'item10' / 'quot_pyth.out'):
    i = l.index('(m,n)=('); j = l.index(')', i + 7)
    m, n = map(int, l[i+7:j].split(','))
    R[(m, n)] = ast.literal_eval(l[l.index('{'):].strip())
OPEN = {(11165, 7548), (12201, 7360), (12204, 9853), (13348, 3795), (13899, 1180), (12703, 2767)}
tally = {'open': [0, 0], 'closed': [0, 0], 'pyth': [0, 0]}
for (m, n), rk in R.items():
    cls = classes(m, n)
    mu = {k: len(v) for k, v in REP.items()}
    iso = []
    for a in REP:
        for b in REP:
            if a < b and cls[b][0] in cls[a][1]:
                iso.append(a + '~' + b); mu[a] += len(REP[b]); mu[b] += len(REP[a])
    rank = {}
    for k, names in REP.items():
        lo = max(rk[x][0] for x in names if rk[x][0] != 'err'); up = min(rk[x][1] for x in names if rk[x][0] != 'err')
        rank[k] = (lo, up)
    dm = [k for k in REP if rank[k][1] < mu[k]]
    maybe = [k for k in REP if rank[k][0] < mu[k] and k not in dm]
    kind = 'open' if (m, n) in OPEN else ('pyth' if m < 200 else 'closed')
    tally[kind][0] += 1; tally[kind][1] += 1 if dm else 0
    print("%-6s (%5d,%5d) isog %-10s mu_lower %s ranks %s DM-applicable on %s; not excluded on %s"
          % (kind, m, n, ','.join(iso) or '-', mu, rank, dm or 'NONE', maybe), flush=True)
print("TALLY (rows, rows with some quotient of certified rank < mu_lower):", tally)
