# Written by an AI model (the round-23 long-running session), not read by a person. [This line added by I25.]
import sys, time, flint
sys.path.insert(0, sys.argv[1])
import l3_minors as L
T = L.load(sys.argv[2]); M = L.minors(T, -2)
p = 67108763
R = flint.nmod_mpoly_ctx.get(('x', 'u'), p)
Mp = [R.from_dict({k: int(v) % p for k, v in m.to_dict().items()}) for m in M]
t0 = time.time(); r01 = Mp[0].resultant(Mp[1], 'u'); print('res', time.time() - t0, r01.degrees(), len(r01))
