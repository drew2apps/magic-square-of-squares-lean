#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.
Item 4: the partner step, direction.  With FullSquares m n t: F0 = m^2 + n^2 t^2, F8 = n^2 + m^2 t^2,
F4 = (m^2+n^2)(t^2+1)/2, L = F4 - 2mnt, U = F4 + 2mnt (ExchangeCensus.lean), check that the five forms of
(m+n, m-n) at t' = (t+1)/(t-1) are squares times the five forms of (m, n) at t (as partner_forms states), and
evaluate at (m, n) = (627, 364) -> (991, 263) and (440, 279) -> (719, 161); the degenerate sets correspond."""
import sympy as sp
m, n, t = sp.symbols('m n t')
def forms(M, N, T):
    S = M**2 + N**2; F4 = S*(T**2 + 1)/2
    return dict(F0=M**2 + N**2*T**2, F8=N**2 + M**2*T**2, F4=F4, L=F4 - 2*M*N*T, U=F4 + 2*M*N*T)
tp = (t + 1)/(t - 1)
A = forms(m + n, m - n, tp); B = forms(m, n, t)
# expected: F0' = 4 L/(t-1)^2, F8' = 4 U/(t-1)^2, F4' = 4 F4/(t-1)^2, L' = 4 F0/(t-1)^2, U' = 4 F8/(t-1)^2
exp = dict(F0='L', F8='U', F4='F4', L='F0', U='F8')
for k, kk in exp.items():
    assert sp.simplify(A[k] - 4*B[kk]/(t - 1)**2) == 0, k
print('partner_forms (unhalved): forms of (m+n, m-n) at (t+1)/(t-1) = (2/(t-1))^2 * forms of (m,n) at t, permuted:', exp)
for (mm, nn) in ((627, 364), (440, 279)):
    print('  (%d,%d) -> (%d,%d) = (m+n, m-n); coprime: %s' % (mm, nn, mm + nn, mm - nn, sp.gcd(mm + nn, mm - nn) == 1))
# degenerate parameters: (m,n) square type: t = +-1; t' = (t+1)/(t-1): t = -1 -> t' = 0; t = 1 excluded (t' = inf)
for t0 in (-1, 0, 2, sp.Rational(1, 3)):
    print('  t = %s -> t\' = %s' % (t0, sp.nsimplify((sp.Rational(t0) + 1)/(sp.Rational(t0) - 1))))
print("  so t' in {0} (the only rational t' left by the (991,263) / (719,161) closure) forces t = -1 (degenerate);"
      " t = 1 is degenerate itself and is outside the lemma's hypothesis t - 1 != 0.")
