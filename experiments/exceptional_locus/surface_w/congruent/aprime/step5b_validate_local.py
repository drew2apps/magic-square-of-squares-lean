# Written with Claude (an AI model). Tier D. Validation of the local test of step5_certs.local_cert against the
# independent pair-image code of push_lawAB (goodimg.good_pair_image, five forms): if e = 1 occurs in the F_p-image of
# F_tau, then S2 (fewer conditions) must have F_p-points. Also: the twist e = ab of S2 (containing the degenerate
# rational points) must have F_p-points at every good p.
import sys, json, itertools
sys.dont_write_bytecode = True
sys.path.insert(0, '../../fibre_laws')
sys.path.insert(0, '.')
import goodimg
from step5_certs import has_pts, sqtab, pari
T = json.load(open('step2_tprime_ranks.json'))
viol = tests = twist_fail = disagree_conv = 0
for k in T:
    r, s = map(int, k.split(','))
    if r > 100: continue
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2
    for p in range(5, 300, 4):
        if not pari.isprime(p) or not goodimg.is_good(r, s, p): continue
        io = int(pari.sqrt(pari.Mod(-1, p)).lift())
        L = {'Z1p': (a, b*io), 'Z1m': (a, -b*io), 'Z2p': (b, a*io), 'Z2m': (b, -a*io), 'wp': (1, io), 'wm': (1, -io)}
        tab = sqtab(p)
        def prod(cs):
            cnt = {}
            for c in cs:
                for kk in c: cnt[kk] = cnt.get(kk, 0) ^ 1
            return tuple(sorted(kk for kk, v in cnt.items() if v))
        gens = [('Z1p', 'Z1m'), ('Z2p', 'Z2m'), ('Z1p', 'Z2p'), ('wp', 'wm')]
        chars = [c for c in {prod(c) for n in range(1, 5) for c in itertools.combinations(gens, n)} if c]
        h2 = has_pts(p, L, chars, tab)
        img = goodimg.good_pair_image(r, s, p)
        ce0 = goodimg.chi(abs(a*b), p)
        e1 = any(c[0] == ce0 for c in img)
        tests += 1
        if e1 and not h2: viol += 1
        # twist by ab: condition ab * Z1p Z2p square: emulate by a constant factor via an extra 'form' (ab, 0)
        L2 = dict(L); L2['c'] = (a*b % p, 0)   # constant ab (t2 coefficient 0 -> vanishes only at t1 = 0 ... use t-independent)
        # constant factor must not vanish: evaluate characters with c treated as constant ab
        def has_twist():
            for (t1, t2) in [(1, 0)] + [(z, 1) for z in range(p)]:
                val = {kk: (c1*t1 + c2*t2) % p for kk, (c1, c2) in L.items()}
                zero = [kk for kk, v in val.items() if v == 0]
                ok = True
                for ch in chars:
                    if zero and zero[0] in ch: continue
                    v = 1
                    for kk in ch: v = v * val[kk] % p
                    nab = sum(1 for g in [('Z1p', 'Z2p')] if False)
                    # characters with odd total in {Z1p,Z2p,Z1m,Z2m}-pairing to the Z1Z2 generators get the factor ab:
                    # Z1p Z2p and Z1m Z2m each carry ab; C1, C2, Wt do not. Parity of (#Z1p + #Z2p) when ch is written
                    # in generators: Z1pZ2p-count parity = number of Z2p in ch (C2 = Z2pZ2m doesn't contain... ) -> use
                    # rule: ch contains Z2p xor Z2m? both C2 and the twist generators contain Z2; ab-power = [Z2p in ch]
                    # + [Z2m in ch] - [both] ... computed below
                    e_ab = (('Z2p' in ch) + ('Z2m' in ch)) % 2 ^ 0
                    if ('Z1p' in ch) != ('Z2p' in ch) and ('Z1m' in ch) != ('Z2m' in ch): pass
                    if not tab[v * pow(a*b % p, e_ab_count(ch), p) % p]: ok = False; break
                if ok: return True
            return False
        def e_ab_count(ch):
            # write ch = C1^x C2^y (Z1pZ2p)^z Wt^w (Z1mZ2m = C1 C2 (Z1pZ2p)^-1): ab-power = z + (z' for Z1mZ2m)
            # solve: Z1p: x+z, Z1m: x+z', Z2p: y+z, Z2m: y+z'  (mod 2) with z' the Z1mZ2m exponent; choose x = 0
            z = 'Z1p' in ch; zp = 'Z1m' in ch; return (z + zp) % 2 if False else (int(z) + int(zp))
        if not has_twist(): twist_fail += 1
print(f'tests {tests}; violations (e=1 in F_tau image but S2(F_p) empty): {viol}; twist e=ab with no F_p point: {twist_fail}')
