# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# conn: the connector pieces C_AB: y^2 = L3 L4 L3b L4b and C_AC: y^2 = L1 L2 L1b L2b (normalised at X = 1).
# The cross height B_XY = <psi_X, psi_Y> (psi = centred map 2 phi - P) is bounded on W_XY iff an explicit K-rational
# class c_XY in Jac(C_{X+Y})(K) is torsion. So: (1) Q-models of Jac(C_conn) and the ranks of both Q-twists
# (= the K-rank); rank 0 => c_XY torsion on that fibre. (2) where the K-rank is positive: B_XY(w) at the points
# w over k*Q (Q a K-point of C_conn), k = 1..kmax: bounded <=> c_XY torsion (linear growth in k otherwise).
# Written with Claude (an AI model), agent B3BOX, 23 Dec 2026. Tier D (PARI ellrank / ellheight over Q(i)).
import sys, json, time, signal
sys.path.insert(0, '.')
from b3lib import *
class TO(Exception): pass
def _h(a, b): raise TO()
signal.signal(signal.SIGALRM, _h)
CONN = {'AB': ('A', 'B', [1, 2]), 'AC': ('A', 'C', [5, 6])}
def qmodel(n):
    """Q-form of Jac(C_n): Eq_n (short, over Q) with E_n ~ Eq_n over K; also Eqm_n = (-1)-twist. Defines fromq_n(P)."""
    gp(f'jn = E_{n}.j; jq = if(type(jn) == "t_POLMOD", polcoef(lift(jn), 0, w), jn)')
    assert gp('type(jn) != "t_POLMOD" || polcoef(lift(jn), 1, w) == 0')
    gp('Ej = ellinit(ellfromj(jq))')
    gp(f'dd = (E_{n}.c6 * Ej.c4)/(Ej.c6 * E_{n}.c4)*Mod(1, w^2+1)')
    # find rational q with dd/q a square in K
    gp('sq2 = subst(lift(dd), w, -w)/lift(dd); rts = nfroots(KK, x^2 - sq2); qq = 0; '
       'for(i = 1, #rts, my(z = Mod(rts[i], w^2+1)); foreach([1 + z, 1 + 1/z, z], k, if(k != 0, my(qc = dd/k^2); '
       'if(polcoef(lift(qc), 1, w) == 0, qq = polcoef(lift(qc), 0, w); break(2)))))')
    if gp('qq == 0'): return False
    gp(f'qq = core(numerator(qq)*denominator(qq)); Eq_{n} = ellinit([0, 0, 0, -27*qq^2*Ej.c4, -54*qq^3*Ej.c6]); '
       f'Eqm_{n} = ellinit([0, 0, 0, -27*qq^2*Ej.c4, 54*qq^3*Ej.c6])')
    gp(f'my(m2 = (E_{n}.c6 * Eq_{n}.c4)/(Eq_{n}.c6 * E_{n}.c4), rt = nfroots(KK, x^2 - lift(m2*Mod(1,w^2+1)))); '
       f'muq_{n} = if(#rt, Mod(rt[1], w^2+1), 0)')
    if gp(f'muq_{n} == 0'): return False
    # Eq short (x, y) -> E_n: invert (X1, Y1) = (36x + 3 b2, 108(2Y + a1 x + a3)) scaled by mu
    gp(f'fromq_{n}(P) = if(#P == 1, [0], my(X1 = muq_{n}^2*36*P[1], Y1 = muq_{n}^3*216*P[2], x0, y0); '
       f'x0 = (X1 - 3*E_{n}.b2)/36; y0 = (Y1/108 - E_{n}.a1*x0 - E_{n}.a3)/2; [x0, y0])')
    # check: Eq short model is y^2 = x^3 - 27 c4' x - 54 c6' with c4' = qq^2 c4(Ej) = mu^4-related to E_n's short model
    return True
def cross(X0, Y0, common, XX, yc):
    """B = <psi_X0(w), psi_Y0(w)> over K for w over (XX, yc) in C_conn(K); returns (B, h(psi_X0), h(psi_Y0))."""
    gp(f'XX = {XX}; yc = {yc}')
    gp(f'dA = prod(j=1,4, Lv({PIECES[X0]}[j], XX)/Lv({PIECES[X0]}[j], 1)); cm = prod(j=1,2, Lv({common}[j], XX)/Lv({common}[j], 1))')
    if issq(gp('dA')):
        gp('rA = nfroots(KK, x^2 - lift(dA)); yA = Mod(rA[1], w^2+1); yB = cm*yc/yA; dA = Mod(1, w^2+1)')
    else:
        gp('yA = Mod(zz, zz^2 - lift(dA)); yB = cm*yc/yA')
    gp(f'psA = ellsub(E_{X0}, ellmul(E_{X0}, fwd_{X0}(XX - 1, yA), 2), P_{X0}); psB = ellsub(E_{Y0}, ellmul(E_{Y0}, fwd_{Y0}(XX - 1, yB), 2), P_{Y0})')
    gp(f'mA = toM_{X0}(psA); mB = toM_{Y0}(psB)')
    gp('tw(P) = if(#P == 1, [0], my(xx = lift(P[1]), yy = lift(P[2])); if(type(xx) == "t_POL" && variable(xx) == zz, '
       'if(poldegree(xx, zz) > 0 || polcoef(yy, 0, zz) != 0, error("not in minus part")); [dA*polcoef(xx,0,zz), dA^2*polcoef(yy, 1, zz)]*Mod(1, w^2+1), '
       'if(type(yy) == "t_POL" && variable(yy) == zz, [dA*xx, dA^2*polcoef(yy, 1, zz)]*Mod(1, w^2+1), [xx, yy]*Mod(1, w^2+1))))')
    gp('MdK = ellinit([0, 0, 0, MA*dA^2, MB*dA^3], KK); tA = tw(mA); tB = tw(mB)')
    assert gp('ellisoncurve(MdK, tA)') and gp('ellisoncurve(MdK, tB)')
    hA = float(gp('ellheight(MdK, lift(tA))')); hB = float(gp('ellheight(MdK, lift(tB))'))
    pr = float(gp('ellheight(MdK, lift(tA), lift(tB))'))
    return pr, hA, hB
def run(R, S, kmax, which=('AB', 'AC')):
    setup(R, S)
    for n in 'ABC': piece(n); assert iso_to_M(n)
    out = dict(r=R, s=S)
    for n in which:
        X0, Y0, common = CONN[n]
        piece(n)
        if not qmodel(n): out[n] = 'no Q-model'; continue
        o = {}
        for tag, E in (('q', f'Eq_{n}'), ('qm', f'Eqm_{n}')):
            gp(f'RK = iferr(alarm(60, ellrank(ellminimalmodel({E}, &chg_{tag}), 1)), e, 0)')
            if gp('type(RK) != "t_VEC"'): o['rank_' + tag] = None; o['pts_' + tag] = 0; continue
            o['rank_' + tag] = (int(gp('RK[1]')), int(gp('RK[2]'))); o['pts_' + tag] = int(gp('#RK[4]'))
            gp(f'PTS_{tag} = ellchangepointinv(RK[4], chg_{tag})')
        rows = []
        for tag in ('q', 'qm'):
            if not o.get('pts_' + tag): continue
            # first point, moved to E_n(K)
            if tag == 'q': gp(f'P0 = PTS_q[1]*Mod(1, w^2+1)')
            else: gp(f'P0 = [-PTS_qm[1][1], -ii*PTS_qm[1][2]]*Mod(1, w^2+1)')
            gp(f'EqK = ellinit(Eq_{n}[1..5]*Mod(1, w^2+1)); Q0 = fromq_{n}(P0)')
            if not gp(f'ellisoncurve(E_{n}, Q0)'): rows.append(('map failed', tag)); continue
            for k in range(1, kmax + 1):
                gp(f'Qk = ellmul(E_{n}, Q0, {k})')
                if gp('#Qk == 1'): continue
                XX = gp(f'Xof_{n}(Qk)'); yc = gp(f'yof_{n}(Qk)')
                if str(gp.type(XX)) == 't_INFINITY': continue
                pr, hA, hB = cross(X0, Y0, common, XX, yc); rows.append(dict(tw=tag, k=k, B=round(pr, 6), hA=round(hA, 3), hB=round(hB, 3)))
        o['rows'] = rows; out[n] = o
    return out
if __name__ == '__main__':
    kmax = int(sys.argv[1]); OUT = sys.argv[2]; fibres = [tuple(map(int, t.split('+'))) for t in sys.argv[3].split(',')]
    with open(OUT, 'a') as fo:
        for R, S in fibres:
            t0 = time.time()
            try: o = run(R, S, kmax)
            except Exception as e: o = dict(r=R, s=S, err=str(e)[:300])
            o['t'] = round(time.time() - t0, 1); fo.write(json.dumps(o) + '\n'); fo.flush()
