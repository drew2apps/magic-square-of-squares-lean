# Written by an AI model (Claude), 4 Dec 2026. Cross-check: the other session's selmer_matrix_e08.py
# (2-isogeny descent, its functions loaded unchanged by AST extraction, nothing else of it run)
# against my selm.py (full 2-descent matrix). Usage: xchk.py PKGFILE E08DIR LISTFILE OUT MAXPRIME TLIMIT
import ast, sys, time, math, itertools, signal
pkg, e08dir, lst, out, maxp, tlim = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]), float(sys.argv[6])
src = open(pkg).read(); tree = ast.parse(src)
want = {'vp_int','legendre_int','is_square_qp','quartic_local','primitive_triple','selmer_data','sqf_repr','assert_group'}
mod = ast.Module(body=[n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in want], type_ignores=[])
import sympy as sp
ns = {'sp': sp, 'math': math, 'itertools': itertools}
exec(compile(mod, pkg, 'exec'), ns)
assert want <= set(ns), want - set(ns)
sys.path.insert(0, e08dir); import selm
pairs = [tuple(map(int, l.split()[:2])) for l in open(lst) if l.strip()]
t0 = time.time(); f = open(out, 'w')
f.write("# m n | other: dphi dphihat bound | mine: dimSel2 bound | relation\n")
class TO(Exception): pass
def h(*a): raise TO
signal.signal(signal.SIGALRM, h)
for (m, n) in pairs:
    if time.time() - t0 > tlim: f.write("# time limit reached\n"); break
    A, B, C = ns['primitive_triple'](m, n)
    if max(sp.factorint(2*A*B*C)) > maxp:
        f.write(f"{m} {n} | skipped (prime > {maxp})\n"); continue
    signal.alarm(120)
    try:
        d = ns['selmer_data'](A, B, C, full_table=False)
        d1 = ns['assert_group'](d['sel_phi'], 'phi'); d2 = ns['assert_group'](d['sel_phih'], 'phih')
        und = bool(d['und_phi'] or d['und_phih'])
    except TO:
        f.write(f"{m} {n} | other timed out (120 s)\n"); f.flush(); continue
    finally:
        signal.alarm(0)
    mine = selm.seldim(m, n)
    ob, mb = d1 + d2 - 2, mine - 2
    rel = 'equal' if ob == mb else ('other>mine' if ob > mb else 'OTHER<MINE')
    f.write(f"{m} {n} | {d1} {d2} {ob}{' undecided' if und else ''} | {mine} {mb} | {rel}\n"); f.flush()
f.close()
