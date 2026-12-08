# Written with Claude (an AI model). push4_twist positive control of the twisted code path: pi = 3 + 4i = (2+i)^2,
# N(pi) = 25 (class 1), so "W_25" is W itself, but the code runs with T = pi tau^2 and the fifth form
# |conj(pi) S|^2 = 25 (t1^2 + t2^2) exactly as for a genuine twist. The degenerate points (1:0), (0:1) are rational
# points, so the Selmer set must contain their tuples (and, as on W, nothing else).
import sys
sys.path.insert(0, '.')
from twist_sel import forms_twist, fibre_T, selmer_staged, taus_upto
from sel_review import point_classes
pi = (3, 4); ok = bad = 0
for (r, s) in taus_upto(7)[:30]:
    s1, s2 = fibre_T(pi, r, s); fl = forms_twist(s1, s2, pi)
    if s1*s2*(s1*s1 - s2*s2) == 0: continue          # special T (only possible because k = 25 is a square)
    sel, n0, used, dropped, insol = selmer_staged(fl, s1, s2, 25, 200)
    deg = sorted({point_classes(fl, 1, 0), point_classes(fl, 0, 1)})
    S = sorted(map(tuple, sel)); good = all(t in S for t in deg)
    ok += good; bad += (not good)
    print((r, s), (s1, s2), 'nsel', len(S), 'degenerate tuples inside', good, 'sel == deg', S == deg, insol, dropped, flush=True)
print('control pi = 3+4i: degenerate tuples inside the Selmer set on', ok, 'fibres; missing on', bad)
