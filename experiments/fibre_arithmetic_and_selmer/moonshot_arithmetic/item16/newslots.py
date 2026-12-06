# Written by an AI model (ms), not read by a person.
# Round 10 (bookkeeping): ranks of the genus-1 atom classes that item12/slots.py did not include -- the tau-quotients
# (t -> 1/t, after s = (t - 1)/(t + 1)) of {0,8,L}/{0,8,U} and {0,8,L,4}/{0,8,U,4}, and the two elliptic factors of the
# genus-2 sigma-quotient of {0,8,L,U} -- at the three open rows.  Rank bounds: PARI ellrank, efforts 0,1,2,4, over the
# Q-isogeny class (largest lower bound, smallest upper bound), as in item14/dm_new.py.
import sys, cypari2
_argv = sys.argv[:]
sys.argv = ['jexc.py', '1']
exec(open(__import__('pathlib').Path(__file__).resolve().parent / 'jexc.py').read().split("atoms = genus1_atoms(r, pari(1))")[0])
SLOTS = {'Et1(08L)': 2, 'Et2(08L)': 2, 'E(08L4)': 2, 'Ea(08LU)': 1, 'Eb(08LU)': 1}
def rank_bounds4(E):
    isos = [pari.ellinit(c) for c in pari.ellisomat(pari.ellminimalmodel(E), 0, 1)[0]]
    lo, hi = 0, 99
    for eff in (0, 1, 2, 4):
        for Fc in isos:
            rk = pari.ellrank(Fc, eff); lo = max(lo, int(rk[0])); hi = min(hi, int(rk[1]))
            if lo == hi: return lo, hi
    return lo, hi
rows = [(11165, 7548), (12204, 9853), (13899, 1180)] if len(_argv) < 3 else [(int(_argv[1]), int(_argv[2]))]
for mm, nn in rows:
    at = genus1_atoms(pari(mm), pari(nn))
    for k, slots in SLOTS.items():
        E = ell_of(at[k])
        lo, hi = rank_bounds4(E)
        v = 'DM (rank < slots)' if hi < slots else ('fails (rank >= slots)' if lo >= slots else 'undecided')
        print((mm, nn), "%-9s slots %d  rank [%d,%d]  cond %s  %s" % (k, slots, lo, hi, pari.ellglobalred(pari.ellminimalmodel(E))[0], v), flush=True)
