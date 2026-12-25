# Written with Claude (an AI model). Tier D. c0sym_fix SHOULD-2: the two tails, term by term, in arb.
# LR tail, eps = 1 - rho in (0, 2e-12], r = 1/4: increasing terms evaluated at rho = 1, decreasing ones at rho = 1 - 2e-12.
import sys
sys.path.insert(0, '.')
from flint import arb
import smallrho as S, largerho as L
LOG2 = S.LOG2; OM0 = S.OM0
r = arb(1)/4
one = arb(1); rlo = 1 - arb(2)*arb(10)**-12
# bounds valid for all rho in [rlo, 1):
Ax_hi = L.Aser(r)                     # A(r sqrt rho) <= A(r)
Ay_hi = L.Aser(r/rlo.sqrt())           # A(r/sqrt rho) <= A(r/sqrt(rlo))
Ax_lo = L.Aser(r*rlo.sqrt())
Ay_lo = L.Aser(r)
Dab_hi = (Ay_hi - Ax_lo)/2; Sab_hi = (Ay_hi + Ax_hi)/2
eps_hi = 2*arb(10)**-12
da_up_hi = 2*(eps_hi/(1 + rlo.sqrt())).sqrt()/((1 + rlo.sqrt())*(1 + rlo)).sqrt()
KW = arb(3)/2*LOG2 - S.lam_min_lb()
# c = i, singular part: -8 log d1 + 4 log(da_up/sqrt2) <= 2 log(1/eps) + 4 log 2 + 8*0.27 sqrt(eps) + 8 eps (written), plus:
s1 = (da_up_hi/arb(2).sqrt() + Dab_hi)/OM0; sO = da_up_hi/(arb(2).sqrt()*OM0)
wmax1 = r*r*((1 + r**4)*(1 + 1/r**4)).sqrt()          # at rho = 1 (increasing in rho)
Nmax_i = wmax1 + (1 - rlo*rlo)*r*r
Ri = 4*S.E_up(s1) + 2*Nmax_i.log() - 2*S.lam_min_lb() + 2*S.E_dn(sO) - 2*rlo.log() + 8*KW + 4*(1/r).log()
sing = 4*LOG2 + 8*arb('0.27')*eps_hi.sqrt() + 8*eps_hi
print('LR tail c = i: B_i - 2 log(1/eps) <=', (sing + Ri).upper())
# F_t branch (near t0) for comparison: 2 lam_t0 <= 2(log 2 + E_up(sd) - log(1 - eps_wp(sd)))
sd = (Sab_hi + da_up_hi/arb(2).sqrt())/OM0
print('   F_t branch 2 lam_t0 <=', (2*(LOG2 + S.E_up(sd) - (1 - S.eps_wp(sd)).log())).upper(), ' (the F_y branch is >= 2 log(1/eps) + ... , larger)')
# c = 1: lam_e at dl = da_up + Sab
dl = da_up_hi + Sab_hi; sdl = dl/OM0
lam_e = arb(3)/2*LOG2 + S.E_up(sdl) - (1 - S.eps_wp(sdl) - 2*dl*dl).log()
sa = da_up_hi/OM0
le_lo = arb(3)/2*LOG2 - S.E_dn(sa) - (1 + S.eps_wp(sa) + 2*da_up_hi**2).log()
num = wmax1*(1 - rlo*rlo) + (1 + one)**2*r*r + 2*(1 + r**4)       # (wmax + P1max)(1 - rho^2) <= this
den = rlo*(1 + rlo*rlo)
B1 = 4*lam_e - 4*le_lo + 2*(num/den).log() + 8*KW + 4*(1/r).log()
print('LR tail c = 1: B_1 <=', B1.upper())
# SR tail: E*(rho) = B - 2 log(1/rho) is increasing in rho (every term: A_up, e_up, E_up, E_dn, eps_wp increasing in s or rho;
# -log(1 - rho^2), log(1 + rho^2) increasing; for c = 1 the extra -2 log((1 + rho^2)/(1 - rho^2)) of -sigma(0) is dropped).
b = S.bounds(arb(10)**-4)
for c in ('1', 'i'):
    Ec = b[c]['Bball'] - 2*(arb(10)**4).log()
    if c == '1': Ec = Ec + 2*((1 + arb(10)**-8)/(1 - arb(10)**-8)).log()
    print('SR tail c = %s: E*(1e-4) <=' % c, Ec.upper())
