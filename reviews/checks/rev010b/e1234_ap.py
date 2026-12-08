# Written with Claude (an AI model). rev010_B: own a_p check of push3_qiq's identification Jac D = G^(2c),
# D: y^2 = (c/2)(s1^2 X^2 + s2^2)(bX + a)(aX - b), G: y^2 = x(x^2 + 2a^2b^2 x + N^8 - 4 m^2 a^2 b^2).
import random, math, cypari2
pari = cypari2.Pari()
rng = random.Random(3)
agree = dis = 0; wrong_sep = 0; cases = 0
for trial in range(25):
    r = rng.randint(2, 40); s = rng.randint(1, r - 1)
    if math.gcd(r, s) != 1 or (r - s) % 2 == 0: continue
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s; m = s1*s2
    for c in [1, 7, 17, 23, 7*17, 31]:
        d = 2*c
        A = 2*a*a*b*b; B = N**8 - 4*m*m*a*a*b*b
        G = pari.ellinit([0, d*A, 0, d*d*B, 0])
        Gw = pari.ellinit([0, c*A, 0, c*c*B, 0])   # wrong twist (by c instead of 2c) as a control
        sep = False; cases += 1
        for p in pari.primes(60)[3:]:
            p = int(p)
            if (2*c*a*b*s1*s2*N*B) % p == 0: continue
            inv2 = pow(2, -1, p)
            cnt = 0
            for X in range(p):
                f = c*inv2*(s1*s1*X*X + s2*s2)*(b*X + a)*(a*X - b) % p
                cnt += 1 + pari.kronecker(f, p) if f else 1
            lead = c*inv2*s1*s1*b*a % p
            cnt += 1 + pari.kronecker(lead, p)
            ap = int(pari.ellap(G, p))
            if cnt == p + 1 - ap: agree += 1
            else: dis += 1
            if int(pari.ellap(Gw, p)) != ap: sep = True
        wrong_sep += sep
print('E1234 identification: a_p agree', agree, 'disagree', dis, '; wrong twist separated on', wrong_sep, 'of', cases)
