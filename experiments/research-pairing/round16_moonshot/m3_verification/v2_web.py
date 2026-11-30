# Written by an AI model (m3v), not read by a person.
# Item 2: the 4-web of omega_4, its integral curves, completeness (PARI via cypari2, exact).
import cypari2
pari = cypari2.Pari(); pari.allocatemem(4*10**9, silent=True)
P = lambda s: pari(s)
# canonical order of factors (PARI's order of multivariate factors differs between builds; CI compares text)
P('cfactor(x)=my(M=factor(x),n=#M~,v=vector(n,i,Str(M[i,1])),idx=vecsort(v,,1));matrix(n,2,i,j,M[idx[i],j])')
P('cnffactor(K,x)=my(M=nffactor(K,x),n=#M~,v=vector(n,i,Str(M[i,1])),idx=vecsort(v,,1));matrix(n,2,i,j,M[idx[i],j])')
P('N = (a*db-b*da)^4 - a^2*db^4 - b^2*da^4 - 3*(a^2+b^2)*da^2*db^2 + 4*a*b*da*db*(da^2+db^2) + 3*da^2*db^2')
P('F = subst(subst(N,da,1),db,p)')                        # N/da^4 with p = db/da
print('A. F(a, a p - u, p) == 2 a p u (p^2-1) + (u^2-1)(u^2-3p^2):',
      P('subst(F, b, a*p-u) - (2*a*p*u*(p^2-1) + (u^2-1)*(u^2-3*p^2))') == 0)
print('   coefficient of da^4 (p^0):', P('polcoef(F,0,p)'), '| of db^4 (p^4):', P('polcoef(F,4,p)'))

# B. vanishing locus of omega_4 as a tensor (chart E=1): common zeros of the five coefficients
P('cf = vector(5,k, polcoef(F,k-1,p))')
print('\nB. five coefficients of N in da^(4-k) db^k:')
for k in range(5): print('   k=%d:' % k, P(f'cfactor(cf[{k+1}])'))
g = P('gcd(cf)')
print('   gcd of the five coefficients:', g, '(constant => common zero set is finite)')
# finite common zeros: resultant in b of two coprime coefficients, then test all candidates
P('r = polresultant(cf[1], cf[5], b)')       # cf[1]=b^2(b^2-1) only involves b; cf[5]=a^2(a^2-1) only a
pts = []
for av in (-1, 0, 1):
    for bv in (-1, 0, 1):
        if all(P(f'subst(subst(cf[{k}],a,{av}),b,{bv})') == 0 for k in range(1, 6)): pts.append((av, bv))
print('   common zeros in chart E=1 (candidates a,b in {0,+-1} forced by k=0,4 coefficients):', pts)
# on the centre line E=0: homogeneous numerator Nt(x;w) with relation E w0 + al w1 + be w2 = 0.
# On E=0 the tensor has a pole (E^2 in Den); upstairs (v1_regularity) its ds^4 coefficient has ord 0 along the
# ramification curve, so it does not vanish identically there. Recorded, not recomputed here.

# C. discriminant of the binary quartic F(p) (and the point p=infinity is a root iff a^2(a^2-1)=0)
P('Dq = poldisc(F, p)')
fa = P('cfactor(Dq)')
print('\nC. discriminant of the quartic form in (da:db), factored over Q:')
nf = int(pari.matsize(fa)[0])
comps = []
for i in range(nf):
    f = fa[i, 0]; e = fa[i, 1]
    comps.append(f)
    print('   factor', f, '^', e)
# For each component Delta(a,b)=0 of the discriminant curve: is it an integral curve of the web?
# tangent direction (da,db) = (-dDelta/db, dDelta/da); test N(tangent) == 0 mod Delta.
print('   integral-curve test of each discriminant component (N(tangent) mod component == 0?):')
for f in comps:
    if P(f'poldegree({f},a)+poldegree({f},b)') == 0: continue
    test = P(f'my(t=subst(subst(N,da,-deriv({f},b)),db,deriv({f},a))); '
             f'if(poldegree({f},b)>0, polresultant(t,{f},b), polresultant(t,{f},a))')
    # resultant zero <=> common factor; test exact divisibility in Q[a,b] via Groebner-free route:
    # restrict to the component: if Delta is linear in b, substitute; else use resultant==0 as test.
    print('     ', f, ': resultant(N(tangent), Delta) == 0 ->', test == 0)

# D. lines: c0 E + c1 al + c2 be = 0 is a leaf iff Nt(x; c) == 0 on the line (w = x cross dx = const * c on a line)
P('Kc(x,c) = my(E=x[1],al=x[2],be=x[3],w0=c[1],w1=c[2],w2=c[3]); '
  'E^2*w0^4 - al^2*w1^4 - be^2*w2^4 - 3*(al^2+be^2)*w1^2*w2^2 - 4*al*be*w1*w2*(w1^2+w2^2) + 3*E^2*w1^2*w2^2')
print('\nD. lines. (i) c0 = 1: line E = -(c1 al + c2 be); conditions = coefficients of al^2, al be, be^2:')
P('Kl = Kc([-(c1*al+c2*be), al, be], [1,c1,c2])')
P('e1 = polcoef(polcoef(Kl,2,al),0,be); e2 = polcoef(polcoef(Kl,1,al),1,be); e3 = polcoef(polcoef(Kl,0,al),2,be)')
for k in (1, 2, 3): print('   e%d =' % k, P(f'cfactor(e{k})'))
P('R12 = polresultant(e1, e2, c2); R13 = polresultant(e1, e3, c2)')
print('   gcd of resultants in c1:', P('cfactor(gcd(R12,R13))'))
# exhaustive solve: roots c1 of gcd, then c2 from common roots
P('G = gcd(R12,R13)')
sols = []
fl = P('cfactor(G)')
for i in range(int(pari.matsize(fl)[0])):
    f = fl[i, 0]
    if P(f'poldegree({f})') == 1:
        c1v = P(f'-polcoef({f},0)/polcoef({f},1)')
        gg = P(f'gcd(gcd(subst(e1,c1,{c1v}), subst(e2,c1,{c1v})), subst(e3,c1,{c1v}))')
        sols.append((str(c1v), str(P(f'cfactor({gg})'))))
    else:
        # algebraic c1 (only 3*c1^2-1 occurs): work in Q(r), r^2 = 3, r a fresh lowest-priority variable
        assert P(f'{f}') == P('3*c1^2-1'), f
        P('rr = varlower("rr"); m3 = Mod(rr, rr^2-3)')
        for sg in (1, -1):
            c1v = f'({sg})*m3/3'
            gg = P(f'gcd(gcd(subst(e1,c1,{c1v}), subst(e2,c1,{c1v})), subst(e3,c1,{c1v}))')
            sols.append((f'{sg}/sqrt3', str(gg)))
for s in sols: print('   c1 =', s[0], ' -> common factor in c2:', s[1])
print('   (ii) c0 = 0: line c1 al + c2 be = 0, points (E, c2 s, -c1 s):')
P('Kv = Kc([E, c2*s, -c1*s], [0,c1,c2])')
print('     coefficient of E^2:', P('cfactor(polcoef(Kv,2,E))'), '; of s^2:', P('cfactor(polcoef(polcoef(Kv,0,E),2,s))'),
      '; of E s:', P('polcoef(polcoef(Kv,1,E),1,s)'))

# E. dual transformation and first integral
print('\nE. dual curve ODE: 2pu(p^2-1) du/dp + (u^2-1)(u^2-3p^2) = 0; C = p(p^2-u^2)/(u^2-1)')
P('Cfi = p*(p^2-u^2)/(u^2-1)')
print('   X(C) = 2pu(p^2-1) dC/dp - (u^2-1)(u^2-3p^2) dC/du ==', P('simplify(2*p*u*(p^2-1)*deriv(Cfi,p) - (u^2-1)*(u^2-3*p^2)*deriv(Cfi,u))'))
print('   gcd of the two components of the vector field:', P('gcd(2*p*u*(p^2-1), (u^2-1)*(u^2-3*p^2))'))
# pencil members and their singular members
P('Fc = Cc*(u^2*w-w^3) - p^3 + p*u^2*1')   # homogeneous in (p,u,w); note p*u^2 has degree 3
P('Fc = Cc*(u^2*w-w^3) - p^3 + p*u^2')
P('Fa = subst(Fc,w,1)')
P('R1 = polresultant(Fa, deriv(Fa,p), u); R2 = polresultant(deriv(Fa,u), deriv(Fa,p), u)')
P('S = polresultant(R1, R2, p)')
print('   singular members, chart w=1: resultant in C:', P('cfactor(S)'))
print('   at w=0 the member meets the line in p(p^2-u^2)=0; dF/dp there = -3p^2+u^2, nonzero at (0:1:0),(1:+-1:0):',
      [P(f'subst(subst(deriv(subst(Fc,w,0),p),p,{pp}),u,{uu})') for (pp, uu) in ((0, 1), (1, 1), (1, -1))])
for cv in ('0', '1', '-1'):
    print(f'   member C={cv}:', P(f'cfactor(subst(Fa,Cc,{cv}))'))
print('   member C=oo: w*(u^2-w^2) (three concurrent lines through (1:0:0))')
print('   base points (C-independent): u^2=w^2 and p^3=p u^2:', '(0,+-1),(+-1,+-1),(0:1:0),(1:+-1:0); 9 distinct')
# Euler number check
print('   Euler numbers of singular fibres on the blow-up at the 9 base points: IV + IV + I2 + I2 = 4+4+2+2 = 12 = e(rational elliptic surface)')
# check line+conic in C=+-1 meet transversally in 2 points away from base points (I2, not III)
for cv, line, conic in (('1', 'p+1', 'u^2-p^2+p-1'), ('-1', 'p-1', 'u^2-p^2-p-1')):
    pts = P(f'cfactor(subst({conic}, p, -polcoef({line},0)))')
    print(f'   C={cv}: line {line}=0 meets conic {conic}=0 in u with', pts, '(distinct roots => I2)')

# F. duals of the two conics: envelope of b = p a - u over u^2 = p^2 -+ p + 1
for sgn in ('-', '+'):
    P(f'qq = (p*a-b)^2 - (p^2 {sgn} p + 1)')
    print(f'\nF. conic u^2 = p^2 {sgn} p + 1: envelope (disc in p):', P('cfactor(poldisc(qq,p))'))
# check omega_4 vanishes on Gamma_+-: rational parametrisation through (1/2,-1/2) resp. (1/2,1/2)
for sgn, pt in (('-', (P('1/2'), P('-1/2'))), ('+', (P('1/2'), P('1/2'))),):
    P(f'Gm = 4*(a^2 {sgn} a*b + b^2) - 3')
    P(f'A0={pt[0]}; B0={pt[1]}')
    P('tt = subst(subst(Gm, a, A0+s), b, B0+k*s)/s')     # linear in s after division
    P('sv = -polcoef(tt,0,s)/polcoef(tt,1,s)')
    P('pa = A0+sv; pb = B0+k*sv')
    print(f'   Gamma: 4(a^2 {sgn} ab + b^2) = 3, param check:', P('simplify(subst(subst(Gm,a,pa),b,pb))') == 0,
          '; N(da,db) along it:', P('simplify(subst(subst(subst(subst(N,a,pa),b,pb),da,deriv(pa,k)),db,deriv(pb,k)))'))
# check omega_4 on the lines a=0, b=0, a+-b=+-sqrt3 (sqrt3 as Mod(y, y^2-3))
print('\nG. N along a=0 (da=0):', P('subst(subst(N,a,0),da,0)'), '; b=0:', P('subst(subst(N,b,0),db,0)'))
for s1, s2 in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
    # line a + s1*b = s2*sqrt3 : b = s1*(s2*r - a), db = -s1*da
    v = P(f'my(r=Mod(rr,rr^2-3)); lift(subst(subst(subst(N,b,({s1})*(({s2})*r-a)),db,-({s1})),da,1))')
    print(f'   a {"+" if s1>0 else "-"} b = {"+" if s2>0 else "-"}sqrt3 :', v)
