# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_parity. INT094 added this line and made the machine paths relative; nothing else changed.
# Conductor's check: fixed c4, c6 = 2^v * u -> 0 2-adically; the Q_2-class must be eventually constant (Delta valuation bounded).
import cypari2, random
pari = cypari2.Pari(); pari.allocatemem(10**9)
rng = random.Random(11)
for trial in range(5):
    u4 = rng.randrange(1, 10**6, 2)*rng.choice([1,-1]); u6 = rng.randrange(1, 10**6, 2)
    c4 = 4*u4
    seq = []
    for v in range(20, 200):
        E = pari.ellinit([0,0,0,-27*c4,-54*(2**v*u6)])
        seq.append(int(pari.ellrootno(E,2)))
    jumps = [20+i for i in range(1,len(seq)) if seq[i]!=seq[i-1]]
    vD = int(pari.valuation(pari("(e)->e.disc")(pari.ellinit([0,0,0,-27*c4,-54*(2**150*u6)])), 2))
    print(u4 % 16, 'v2(disc)=', vD, 'jumps at v=', jumps, 'tail value', seq[-1])
