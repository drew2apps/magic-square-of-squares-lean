# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# K1/K4: the R6 quadruple at larger tau: is the odd twist at its forced rank mu - 1 (DM-certified), above it (blocked
# on the quadruple), or undecided? Uses wildA's sel46.fibre (PARI ellrank effort 1). Written with Claude (an AI model),
# agent RANKSTONES. Tier D.
import sys, json, random, math, time, signal
sys.path.insert(0, 'inputs')
import sel46
random.seed(int(sys.argv[1])); R0, R1, tl, outf = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
t00 = time.time()
with open(outf, 'a') as fo:
    while time.time() - t00 < tl:
        r = random.randint(R0, R1); s = random.randint(1, r - 1)
        if (r - s) % 2 == 0 or math.gcd(r, s) != 1: continue
        signal.alarm(60)
        try: o = sel46.fibre(r, s); st = 'ok'
        except sel46.TO: o = None; st = 'timeout'
        except Exception as e: o = None; st = 'err ' + str(e)[:60]
        signal.alarm(0)
        fo.write(json.dumps(dict(r=r, s=s, st=st, o=o)) + '\n'); fo.flush()
