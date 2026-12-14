# Written with Claude (an AI model). Tier D. Numerical Weierstrass p-function of the square lattice omega1 (Z + iZ) of
# y^2 = x^3 - x (x = p(z)), vectorised in numpy (double precision; used ONLY as a prefilter, hits are rechecked exactly).
# p(omega1 u) = (pi/omega1)^2 [ -1/3 + 2 sum_{n>=1} csch^2(pi n) + sum_{|n|<=NT} csc^2(pi (u + n i)) ],  u reduced mod Z[i].
# Release 0.9.2 (R092): the Weierstrass p-function of the square lattice, used by mwsearch.py. Supports the LEDGER row
# "Searches and censuses of W" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import numpy as np
OMEGA1 = 2.6220575542921198104648395898911194136827549514316
NT = 7
C0 = -1.0/3.0 + 2.0*sum(1.0/np.sinh(np.pi*n)**2 for n in range(1, 30))
def p1(u):
    u = np.asarray(u, dtype=np.complex128)
    u = (u.real - np.round(u.real)) + 1j*(u.imag - np.round(u.imag))
    acc = np.zeros(u.shape, dtype=np.complex128) + C0
    for n in range(-NT, NT + 1):
        acc += 1.0/np.sin(np.pi*(u + 1j*n))**2
    return (np.pi/OMEGA1)**2 * acc
