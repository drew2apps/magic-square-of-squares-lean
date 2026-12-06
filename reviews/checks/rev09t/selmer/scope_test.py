# Written by an AI model (REV09-T), not read by a person.
# Scope test: apply the Selmer rule of tier_c_w2 Theorem 1 and the root-number closed forms of Theorems 1-2 (as
# implemented in sel_indep.py / rn_indep.py) to coprime ratios with m, n BOTH ODD (outside the proofs' hypothesis
# "m - n odd") and count disagreements with PARI. Disagreements show that the hypothesis is needed in the stated claims.
import sys, os, importlib.util, cypari2
HERE = os.path.dirname(os.path.abspath(__file__))
from math import gcd
def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path); mod = importlib.util.module_from_spec(spec)
    src = open(path).read().split("random.seed(")[0]  # definitions only, not the main loop
    exec(compile(src, path, 'exec'), mod.__dict__); return mod
sel = load(os.path.join(HERE, 'sel_indep.py'), 'sel')
rn = load(os.path.join(HERE, '..', 'rootnum', 'rn_indep.py'), 'rn')
pairs = [(m, n) for m in range(3, 61, 2) for n in range(1, m, 2) if gcd(m, n) == 1]
ms = 0; m08 = 0; mLU = 0
for (m, n) in pairs:
    d_rule = sel.rule(m, n); d_pari, iso = sel.pari_sel(m, n)
    ms += d_rule != d_pari
    w08, wLU, wE = rn.local_forms(m, n)
    E08, ELU, Ep = rn.curves(m, n)
    m08 += rn.glob(w08) != int(rn.pari.ellrootno(E08)); mLU += rn.glob(wLU) != int(rn.pari.ellrootno(ELU))
print(f'both-odd coprime ratios m < 61: {len(pairs)}; Selmer rule vs PARI mismatches: {ms}; root-number forms vs PARI mismatches: E_08 {m08}, E_LU {mLU}')
