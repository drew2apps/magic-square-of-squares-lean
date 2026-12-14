# Written with Claude (an AI model). push4_twist control: the twisted-descent code with pi = 1 (k = 1) must give the
# reviewer's result on W: Selmer set = the two degenerate tuples (sigma = 1, sigma = 1+i), whatever the prime order.
# Release 0.9.2 (R092): control: with k = 1 the twisted descent gives back W's degenerate tuples (control_k1_out.txt).
# Supports the LEDGER row "The corner law, the twisted surfaces W_k and Lemma P" (section "The surface W", tier D);
# README: experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys, json
sys.path.insert(0, '.')
from twist_sel import run, forms_twist, fibre_T
from sel_review import point_classes
ok = bad = 0
for (r, s) in [(2,1),(4,1),(5,2),(4,3),(6,1),(7,2),(8,3),(9,4),(3,-2),(5,-2),(8,-5)]:
    d = run(1, (1, 0), r, s, 200)
    s1, s2 = d['s']; fl = forms_twist(s1, s2, (1, 0))
    deg = sorted([point_classes(fl, 1, 0), point_classes(fl, 0, 1)])
    good = sorted(map(tuple, d['sel'])) == deg
    ok += good; bad += (not good)
    print(d['tau'], d['s'], 'nsel', d['nsel'], 'sel==deg', good, d['insol'], d['secs'], flush=True)
print('control k=1: agree', ok, 'disagree', bad)
