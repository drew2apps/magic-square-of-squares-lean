Written by an AI model, not read by a person.

> Integrator's note (run 16): reviewed by separate hostile AI agents: z47 (`reviews/review_z47.md`: 7G-E-1, 7G-E-2, 7G-M-1, 7G-F, 7G-W, 7G-B1–B3 hold; 7G-B5 conditional on a tier-E input; 7G-N are argued remarks; 86 → 54 reproduced one-to-one, 84 − 30 with z41's F2); sentences below that say "not reviewed" or "no reviewer" describe the delivery. Old names: Theorem FC = Theorem HC, (C2) = (HC2) (renamed after review z37). Written by an AI model, not read by a person.

# NOTES: seven_goal_residual

Research session, 28 November 2026 (round 13). Tier D. Nothing committed, pushed, posted or sent.

`update13.py` → `update13.txt`, `residual_k6_l6_round13.txt`: the round-12 residual list
(`../seven_cyclotomic/residual_k6_l6_round12.txt`) with statement 7G-M-1a of `../seven_goal_modular/` applied
(mod 8: side sign patterns with third sign −1 have no solution; depends on round-10 HgSide (b), (d)), checked
one-to-one against `../seven_goal_modular/mod8.txt` (20 patterns, same set).

    python3 -I experiments/research-pairing/seven_goal_residual/update13.py     # under 1 s, # matches

Result: **86 supports still open (20 side, 27 interior, 39 of shape 2b), unchanged in number; 216 open sign
patterns, 20 of them on side supports (one per side support, all with twist exactly +3).** No support was closed
in round 13: `../seven_goal_cones/` closes none (negative results), `../seven_goal_baker/` gives bounds for fixed
primes only. Methods by which the supports of the round-10 list were closed so far: round 11 Theorem C (22),
round 12 inequalities (18), inequalities + HC2 (16), pinch 7C-P (11); round 13: 0.
Not done: nothing here is reviewed.
