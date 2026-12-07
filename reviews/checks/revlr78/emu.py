# REV-LR78: a Python transcription of LeanRank.QF78 Tree.lean `Spec.run` (integer semantics), used only to pick a
# forged witness that should fail; Lean is the judge.
import re, sys
def emod(a, m): return a % m              # m > 0
def ediv(a, m): return (a - emod(a, m)) // m  # Euclidean division for m > 0
def ev(F, r, s): a, b, c = F; return a*(r*r) + b*(r*s) + c*(s*s)
def e0(F, x0): a, b, c = F; return a*(x0*x0) + b*x0 + c
def e1(F, x0, q): a, b, c = F; return q*(2*a*x0 + b)
def e2(F, q): a, b, c = F; return q*q*a
def qrI(p, z): return pow(emod(z, p), (p - 1)//2, p) % p == 1
def vp(p, fuel, x):
    v = 0
    for _ in range(fuel):
        if x % p == 0: x = ediv(x, p); v += 1
        else: break
    return v
def isVal(p, v, x): return emod(x, p**v) == 0 and emod(ediv(x, p**v), p) != 0
def splKill(p, N, E, x0, q):
    e = e0(E, x0); v = vp(p, N, e)
    return v < N and isVal(p, v, e) and emod(e1(E, x0, q), p**(v+1)) == 0 and emod(e2(E, q), p**(v+1)) == 0 and \
        (v % 2 == 1 or not qrI(p, ediv(e, p**v)))
def nrmKill(p, fuel, C, x0, q):
    D, z1, z2 = C
    a0, b0 = e0(z1, x0), e0(z2, x0)
    v = min(vp(p, fuel, a0), vp(p, fuel, b0))
    a, b = ediv(a0, p**v), ediv(b0, p**v); P = p**(v+1)
    return emod(D, p) != 0 and emod(a0, p**v) == 0 and emod(b0, p**v) == 0 and (emod(a, p) != 0 or emod(b, p) != 0) and \
        emod(e1(z1, x0, q), P) == 0 and emod(e2(z1, q), P) == 0 and emod(e1(z2, x0, q), P) == 0 and emod(e2(z2, q), P) == 0 and \
        (v % 2 == 1 or (emod(a*a - D*(b*b), p) != 0 and not qrI(p, a*a - D*(b*b))))
def ramKill(p, fuel, C, x0, q):
    D, z1, z2 = C
    Dp = ediv(D, p); a0, b0 = e0(z1, x0), e0(z2, x0)
    w, j = vp(p, fuel, a0), vp(p, fuel, b0); Pw, Pj = p**(w+1), p**(j+1)
    if not (emod(D, p) == 0 and emod(Dp, p) != 0): return False
    o1 = isVal(p, w, a0) and emod(e1(z1, x0, q), Pw) == 0 and emod(e2(z1, q), Pw) == 0 and not qrI(p, ediv(a0, p**w) * Dp**(w % 2))
    o2 = isVal(p, j, b0) and emod(a0, Pj) == 0 and emod(e1(z1, x0, q), Pj) == 0 and emod(e2(z1, q), Pj) == 0 and \
        emod(e1(z2, x0, q), Pj) == 0 and emod(e2(z2, q), Pj) == 0
    return o1 or o2
def emb(C, rho, P):
    D, z1, z2 = C
    return tuple(emod(z1[i] + rho*z2[i], P) for i in range(3))
def condKill(ctx, p, C, x0, q):
    if ramKill(p, 2*ctx['N'], C, x0, q) or nrmKill(p, ctx['N'], C, x0, q): return True
    for (D, pp, rho) in ctx['rhos']:
        if D == C[0] and pp == p:
            P = p**ctx['N']
            return splKill(p, ctx['N'], emb(C, rho, P), x0, q) or splKill(p, ctx['N'], emb(C, -rho, P), x0, q)
    return False
def killAt(ctx, p, cs, x0, q): return any(condKill(ctx, p, C, x0, q) for C in cs)
def treeA(ctx, p, cs, f, x0, k):
    if killAt(ctx, p, cs, x0, p**k): return True
    if f == 0: return False
    return all(treeA(ctx, p, cs, f-1, x0 + p**k * t, k+1) for t in range(p))
def swap(C): D, z1, z2 = C; return (D, (z1[2], z1[1], z1[0]), (z2[2], z2[1], z2[0]))
def treeTop(ctx, p, fuel, cs):
    return all(treeA(ctx, p, cs, fuel, x, 1) for x in range(p)) and treeA(ctx, p, [swap(C) for C in cs], fuel, 0, 1)
def keyM(M, x, y): return M*emod(x, M) + emod(y, M)
def maskOf(ctx, D, M):
    for (d, m, mask) in ctx['masks']:
        if d == D and m == M: return mask
    return None
def maskKill(ctx, M, C, r, s):
    mask = maskOf(ctx, C[0], M)
    if mask is None: return False
    return not ((mask >> keyM(M, ev(C[1], r, s), ev(C[2], r, s))) & 1)
def tabPTest(ctx, p, M, cs):
    return all(any(maskKill(ctx, M, C, r, 1) for C in cs) for r in range(M)) and \
        all(s % p != 0 or any(maskKill(ctx, M, C, 1, s) for C in cs) for s in range(M))
def run(ctx, cs, T):
    kind = T[0]
    if kind == 'none': return False
    if kind == 'tree':
        p, fuel = T[1], T[2]
        return p in ctx['primes'] and p != 2 and treeTop(ctx, p, fuel, cs)
    if kind == 'tabP':
        p, j = T[1], T[2]
        return p in ctx['primes'] and j > 0 and tabPTest(ctx, p, p**j, cs)
    raise ValueError(T)
def qfCond(D, A, B, C, eta, k):
    # Map.lean qfCond: z1 coeffs k*(X.re*η.re − D*X.im*η.im), z2 coeffs k*(X.im*η.re − X.re*η.im)
    z1 = tuple(k*(X[0]*eta[0] - D*(X[1]*eta[1])) for X in (A, B, C))
    z2 = tuple(k*(X[1]*eta[0] - X[0]*eta[1]) for X in (A, B, C))
    return (D, z1, z2)
def prods(S):
    if not S: return [1]
    p, rest = S[0], S[1:]
    r = prods(rest); return r + [p*v for v in r]
def classesOf(S): pr = prods(S); return pr + [-v for v in pr]
# --- parsing helpers for a class file
def parse_ctx(s):
    c = s[s.index('def ctx : Ctx where'):]
    N = int(re.search(r'N := (\d+)', c).group(1))
    primes = [int(x) for x in re.search(r'primes := \[(.*?)\]', c).group(1).split(',')]
    rhos = [tuple(map(int, t)) for t in re.findall(r'\((-?\d+), (\d+), (-?\d+)\)', re.search(r'rhos := \[(.*?)\]\n', c).group(1))]
    masks = [tuple(map(int, t)) for t in re.findall(r'\((-?\d+), (\d+), (\d+)\)', re.search(r'masks := \[(.*?)\]\n', c).group(1))]
    return dict(N=N, primes=primes, rhos=rhos, masks=masks)
def parse_field(s, name):
    c = s[s.index(f'def {name} : FieldData where'):]
    c = c[:c.index('\n\n')]
    g = lambda k: tuple(map(int, re.search(k + r' := \((-?\d+), (-?\d+)\)', c).groups()))
    return dict(D=int(re.search(r'D := (-?\d+)', c).group(1)), A=g('A'), B=g('B'), C=g('C'), eta=g('η'),
                S=[int(x) for x in re.search(r'S := \[(.*?)\]', c).group(1).split(',')])
def parse_sp(s, name):
    c = re.search(r'def ' + name + r' : List Spec := \[(.*?)\]\n', s).group(1)
    out = []
    for t in c.split(', '):
        t = t.strip()
        if t == '.none': out.append(('none',))
        else:
            k, a, b = t.split(); out.append((k[1:], int(a), int(b)))
    return out
