"""Written by an AI model (g2), not read by a person.
Magma twin of knet8.py (d = 8, K0 alone through a network of totally even Klein lines), EVIDENCE mod p:
normalisations by random affine hyperplanes instead of case splits (a solution is missed only if it lies on the
random hyperplane: probability ~ 1/p per solution).  For each case (deg tau per line in {1, 2}): unit ideal?, else
RadicalDecomposition; positive-dimensional components are composite (rigidity, all redundancies normalised) and
skipped; for each 0-dimensional component a point over GF(p^e) gives the whole curve (nine forms from three) and
its (b, r, genus) -- printed.  usage: gen_knet_magma.py prefix p "K0" [seed]"""
import sys, itertools, random
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] / 'q1'))
from g2lib import CELLS, GRID
from sage.all__sagemath_singular import PolynomialRing, GF, QQ, matrix, vector
pre, p = sys.argv[1], int(sys.argv[2]); K0 = [tuple(int(v) for v in x.split(',')) for x in sys.argv[3].split(';')]
rnd = random.Random(int(sys.argv[4]) if len(sys.argv) > 4 else 2026)
F0 = GF(p)
def mid(T):
    for m in T:
        o = sorted(c for c in T if c != m)
        if (o[0][0] + o[1][0], o[0][1] + o[1][1]) == (2 * m[0], 2 * m[1]): return o[0], m, o[1]
def XYZ(u, v): return (u ** 2 - 2 * u * v - v ** 2, u ** 2 + 2 * u * v - v ** 2, u ** 2 + v ** 2)
lines = [T for T in GRID if T <= set(K0)]
chosen = []
if lines:
    chosen.append(lines[0]); rest = lines[1:]
    while rest:
        nxt = next((T for T in rest if any(T & C for C in chosen)), rest[0]); chosen.append(nxt); rest.remove(nxt)
covered = set().union(*chosen) if chosen else set()
gen = [c for c in K0 if c not in covered]
Mk = matrix(QQ, [[1, c[0], c[1]] for c in K0]).transpose()
kern = [{K0[i]: v[i] for i in range(len(K0)) if v[i] != 0} for v in Mk.right_kernel().basis()]
def kvec(T):
    o1, m, o2 = mid(T); return {o1: 1, o2: 1, m: -2}
def rk(vs): return matrix(QQ, [[v.get(c, 0) for c in K0] for v in vs]).rank() if vs else 0
klein_rels = [kvec(T) for T in chosen]; extra = []
for v in kern:
    if rk(klein_rels + extra + [v]) > rk(klein_rels + extra): extra.append(v)
basis = next(tr for tr in itertools.combinations(K0, 3) if matrix(QQ, [[1, c[0], c[1]] for c in tr]).rank() == 3)
Mb = matrix(QQ, [[1, c[0], c[1]] for c in basis]).transpose()
lams = [Mb.solve_right(vector(QQ, [1, c[0], c[1]])) for c in CELLS]
def hyper(vs):   # random affine hyperplane sum r_i v_i = 1
    return sum(F0(rnd.randrange(1, p)) * v for v in vs) - 1
def build(deltas):
    names = []
    for k, T in enumerate(chosen): names += ['h%d_%d' % (k, j) for j in range(3)] + ['u%d_%d' % (k, j) for j in range(6)]
    for n, c in enumerate(gen): names += ['g%d_%d' % (n, j) for j in range(5)]
    names += ['z', 't', 's']
    R = PolynomialRing(F0, names, order='degrevlex'); G = R.gens_dict(); t, s = G['t'], G['s']
    eqs = []; rab = R(1); S = {}
    for k, T in enumerate(chosen):
        hv = [G['h%d_%d' % (k, j)] for j in range(3)]; uv = [G['u%d_%d' % (k, j)] for j in range(6)]
        if deltas[k] == 1:
            h = hv[0] * t ** 2 + hv[1] * t * s + hv[2] * s ** 2
            if k == 0: tau = (t, s); eqs += uv + [hyper(hv)]
            else:
                tau = (uv[0] * t + uv[1] * s, uv[2] * t + uv[3] * s); eqs += [uv[4], uv[5], hyper(uv[:4])]
                rab *= (uv[0] * uv[3] - uv[1] * uv[2])
        else:
            h = R(1); eqs += hv
            if k == 0:
                tau = (uv[0] * t ** 2 + uv[2] * s ** 2, uv[3] * t ** 2 + uv[5] * s ** 2)
                eqs += [uv[1], uv[4], hyper([uv[0], uv[3]]), hyper([uv[2], uv[5]])]; rab *= (uv[0] * uv[5] - uv[2] * uv[3])
            else:
                tau = (uv[0] * t ** 2 + uv[1] * t * s + uv[2] * s ** 2, uv[3] * t ** 2 + uv[4] * t * s + uv[5] * s ** 2)
                M = matrix(R, [[uv[0], uv[1], uv[2], 0], [0, uv[0], uv[1], uv[2]], [uv[3], uv[4], uv[5], 0], [0, uv[3], uv[4], uv[5]]])
                rab *= M.det()
        o1, m, o2 = mid(T); X, Y, Z = XYZ(*tau)
        for c, q in ((o1, X), (m, Z), (o2, Y)):
            v = h * q
            if c in S: diff = S[c] - v; eqs += [diff.coefficient({t: 4 - j, s: j}) for j in range(5)]
            else: S[c] = v
    for n, c in enumerate(gen): S[c] = sum(G['g%d_%d' % (n, j)] * t ** (4 - j) * s ** j for j in range(5))
    for v in extra:
        e = sum(F0(coef) * S[c] ** 2 for c, coef in v.items()); eqs += [e.coefficient({t: 8 - j, s: j}) for j in range(9)]
    eqs.append(G['z'] * rab - 1)
    eqs = [e for e in eqs if e != 0]
    bas = [[S[c].coefficient({t: 4 - j, s: j}) for j in range(5)] for c in basis]
    return names[:-2], eqs, bas
GEN = '''
procedure Report(I, bas, lams, p, tag)
  if 1 in I then printf "%o: unit\\n", tag; return; end if;
  comps := RadicalDecomposition(I);
  out := [];
  for Q in comps do
    if Dimension(Q) gt 0 then Append(~out, "posdim"); continue; end if;
    found := false;
    for e in [1, 2, 3, 4, 6, 8, 12] do
      V := Variety(Q, GF(p^e));
      if #V gt 0 then
        pt := V[1]; FF := GF(p^e); R1<T> := PolynomialRing(FF);
        B := [ &+[ FF!Evaluate(bas[i][j+1], Eltseq(pt)) * T^(4-j) : j in [0..4] ] : i in [1..3] ];
        forms := [ &+[ FF!lams[c][i] * B[i]^2 : i in [1..3] ] : c in [1..9] ];
        if &or[ f eq 0 : f in forms ] then Append(~out, "zero form"); found := true; break; end if;
        labs := []; us := [];
        for f in forms do
          u := {};
          if IsOdd(8 - Degree(f)) then Include(~u, "inf"); if not "inf" in labs then Append(~labs, "inf"); end if; end if;
          for fe in Factorization(f) do
            if IsOdd(fe[2]) then key := Sprint(fe[1]); Include(~u, key); if not key in labs then Append(~labs, key); end if; end if;
          end for;
          Append(~us, u);
        end for;
        degs := [ (l eq "inf") select 1 else 0 : l in labs ];
        for f in forms do for fe in Factorization(f) do k := Index(labs, Sprint(fe[1])); if k gt 0 then degs[k] := Degree(fe[1]); end if; end for; end for;
        b := &+(degs cat [0]);
        M := Matrix(GF(2), #us - 1, Max(#labs, 1), [ [ ((labs[j] in us[i]) select 1 else 0) - ((labs[j] in us[1]) select 1 else 0) : j in [1..Max(#labs,1)] ] : i in [2..#us] ]);
        r := Rank(M); g := 1 + 2^r * (b - 4) / 4;
        Append(~out, Sprintf("(b%o r%o g%o)", b, r, g)); found := true; break;
      end if;
    end for;
    if not found then Append(~out, "nopoint"); end if;
  end for;
  printf "%o: %o\\n", tag, out;
end procedure;
'''
blocks = []
for deltas in itertools.product((1, 2), repeat=len(chosen)):
    names, eqs, bas = build(deltas)
    used = [n for n in names if any(n in str(e) for e in eqs) or any(n in str(x) for row in bas for x in row)]
    used = [n for n in names if n in set(str(v) for e in eqs for v in e.variables()) | set(str(v) for row in bas for x in row for v in (x.variables() if x != 0 and hasattr(x, 'variables') else []))]
    txt = 'P<%s> := PolynomialRing(GF(%d), %d, "grevlex");\n' % (','.join(used), p, len(used))
    txt += 'I := ideal<P | %s>;\n' % ', '.join(str(e).replace(' ', '') for e in eqs)
    txt += 'bas := [ [ P!(%s) : x in [1] ] : i in [1] ];\n' % '0'
    txt = txt.replace("bas := [ [ P!(0) : x in [1] ] : i in [1] ];\n", '')
    txt += 'bas := [ %s ];\n' % ', '.join('[ %s ]' % ', '.join('P!(%s)' % str(x).replace(' ', '') for x in row) for row in bas)
    blocks.append((deltas, txt))
lamtxt = 'lams := [ %s ];\n' % ', '.join('[ %s ]' % ', '.join(str(F0(x)) for x in l) for l in lams)
head = '// Written by an AI model (g2), not read by a person. Generated by gen_knet_magma.py; K0 = %s; Klein lines %s\n' % (sys.argv[3], [sorted(T) for T in chosen]) + GEN + lamtxt
files = []; cur = head
for deltas, txt in blocks:
    blk = txt + 'Report(I, bas, lams, %d, "%s");\n' % (p, ''.join(map(str, deltas)))
    if len(cur) + len(blk) > 45000: files.append(cur); cur = head
    cur += blk
files.append(cur)
for i, f in enumerate(files): open('%s_%02d.m' % (pre, i), 'w').write(f)
print(len(blocks), 'cases,', len(files), 'files', [len(f) for f in files])
