#!/usr/bin/env python3
"""Run REF17's ref17_line.py, unchanged, on the line L_c: y = c x + (5 - 2c) of the pencil instead of its own random
line.  Written by an AI model, not read by a person.
ref17_line.py draws (c1, c0) as the first two randrange calls of random.Random(SEED); this wrapper replaces those two
values (and only those) by (c, 5 - 2c) mod p; every other random draw (the combinations C_j use random.Random(SEED + 7))
is untouched.  usage: python3 -I ref17_on_slope.py REF17_PATH JSON PRIME WHICH SEED C
"""
import random, runpy, sys
ref, js, p, which, seed, c = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4], int(sys.argv[5]), int(sys.argv[6])
_Orig = random.Random
class _R(_Orig):
    def __init__(self, s=None):
        super().__init__(s); self._inject = [c % p, (5 - 2 * c) % p] if s == seed else []
    def randrange(self, *a, **k):
        if self._inject: return self._inject.pop(0)
        return super().randrange(*a, **k)
random.Random = _R
sys.argv = [ref, js, str(p), which, str(seed)]
runpy.run_path(ref, run_name='__main__')
