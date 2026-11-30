#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

The cone conics of E(14, +d) of (627,364) over Q(sqrt 521266): a FINDER (nothing rests on it; the points are
re-checked exactly by rank_fisher5.analyse inside lp_theta4.run2).  It runs lp_theta4's steps (A), (B) for that
curve on the first level-2 lift with the norm-equation finder, writes each conic point to lp_conic_e14_points.json
as soon as it is found (lp_theta4.py's own cache, theta4_E1_hints.json, is written when both are there), and then
computes Theta_4.  History: written for one long call of PARI's rnfisnorm (limit 75 minutes); that run was stopped
after 10 minutes when the finder was corrected (lp_theta4.emb_rows_hp), after which the whole script takes 41 s.

    python3 -I experiments/research-pairing/last_pair_ranks/lp_conic_e14.py [seconds for rnfisnorm, default 4500]

Progress goes to standard output as it happens (with times, so the output is not identical between runs); the
last line is # matches if a value of Theta_4 was obtained, # DIFFERS otherwise.
"""
import sys, json, time
from pathlib import Path
AV0 = list(sys.argv)
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lp_theta4 as LT
LT.AV = ['x', '--find']
LT.RNF_SECONDS = int(AV0[1]) if len(AV0) > 1 else 4500
LT.NSEEDS = 1; LT.ROUNDS = 40
try: LT.TE.pari.allocatemem(4 * 10**9, silent=True)
except Exception as ex: print('allocatemem:', str(ex)[:80], flush=True)
T0 = time.time()
def lg(s=''): print('[%5.0f s] %s' % (time.time() - T0, s), flush=True)
LT.detail = lg; LT.say = lg; LT.TG.say = lg
SIDE = HERE / 'lp_conic_e14_points.json'
orig = LT.find_hint_norm
def wrapped(R, PAIR, log, target=10 ** 11):
    S = json.load(open(SIDE)) if SIDE.exists() else {}
    key = 'E(14,+d)[627,364]|%s|dU=%s|dV=%s' % (PAIR, R['dU'], R['dV'])
    if key in S: lg('      %s: conic point taken from %s' % (PAIR, SIDE.name)); return S[key]
    h = orig(R, PAIR, log, target)
    S[key] = h; S['_note'] = 'Written by an AI model, not read by a person.  Conic points over Q(sqrt 521266) found by lp_conic_e14.py (a finder); inputs, re-checked exactly when used.'
    json.dump(S, open(SIDE, 'w'), indent=1, sort_keys=True)
    lg('      %s: point written to %s' % (PAIR, SIDE.name))
    return h
LT.find_hint_norm = wrapped
name = 'E(14,+d)[627,364]'; es = LT.CURVES[name]
ker, tors, bound = LT.stepA(name, es)
th = LT.stepB(name, es, ker, tors)
lg('Theta_4 value (product of local symbols): %s' % th)
print('# matches' if th in (1, -1) else '# DIFFERS')
