#!/usr/bin/env python3
"""Written with Claude (an AI model), 6 December 2026 (UTC), by the integrator INT31 for release 0.9.1. Not checked by a person.

Second routes for census rows from the forced-class sign laws (Theorems B, B′ and Corollary 4: tier C since the owner's
decision of 7 December 2026; no census count changes).

For every census pair (the 425 of `exceptions1000`, MagicSquareOfSquares/G1Census1000.lean) this script decides, from
the hypotheses of the theorems alone (no curve is computed), whether

  * Theorem B with Corollary 2 (theorem_b/PROOF.md): m, n odd; with {r, s} = {(m+n)/2, (m-n)/2}, s the even one,
    4 | s, N = r² + s² = (m² + n²)/2 not a square, every prime of N ≡ 1 (mod 8) (the family F): <c, s0> = (−1)^{s/4};
  * Theorem B′ (PROOF.md §13 with Lemma A′ of sign_laws/LAWS.md §1): as above but with primes p ≡ 5 (mod 8) allowed
    when (E1) v_p(N) is even and (E2) (d/p) = 1, d the squarefree part of N: <c, s0> = (−1)^{s/4 + Σ v_p(N)/2};
  * Corollary 4 (PROOF.md §10.3, Lean partner map `fullSquares_partner`): an opposite-parity pair R : S is excluded
    when its odd partner (R + S) : (R − S) is excluded by Theorem B or B′ (N = R² + S² not a square, so t ≠ 1)

exclude the pair. A pair is listed when the sign is −1, either directly (odd pair) or through its odd partner
(opposite-parity pair, whose partner may be outside the census). The sign is computed twice, as the product of quartic
symbols Π_{p ≡ 1 (8)} (2/p)₄^{v_p(N)} and in Gauss's form (−1)^{s/4 + Σ_{p≡5(8)} v_p(N)/2}; they must agree.

The census's own closure of each listed pair (method and tier of docs/CENSUS_TABLE.md) is copied into the table: every
listed pair is closed already, so these are second routes only, resting on written proofs checked by separate AI
reviews (tier C since 7 December 2026; tier D when this script was written).

    python3 -I -B check_second_routes.py              compare with census_second_routes.tsv; 'check_second_routes: OK ...'
    python3 -I -B check_second_routes.py --write      rewrite census_second_routes.tsv
    python3 -I -B check_second_routes.py --selftest   planted faults (a flipped sign, a dropped row, a wrong family) refused
Plain Python 3, no packages; it finds the repository from its own place.
"""
import os, re, sys
from math import gcd, isqrt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
TSV = os.path.join(HERE, 'census_second_routes.tsv')


def factor(n):
    out, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1; n //= p
        p += 1 if p == 2 else 2
    if n > 1: out[n] = out.get(n, 0) + 1
    return out


def legendre(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)


def quartic_two(p):
    """(2/p)_4 for p ≡ 1 (mod 8): 2^((p-1)/4) mod p is ±1."""
    v = pow(2, (p - 1) // 4, p)
    assert v in (1, p - 1)
    return 1 if v == 1 else -1


def odd_member_law(m, n):
    """m, n odd coprime, m > n. Returns None if neither Theorem B nor B′ applies, else (law, sign_quartic, sign_gauss, s, fac)."""
    a, b = (m + n) // 2, (m - n) // 2
    r, s = (a, b) if a % 2 else (b, a)          # r odd, s even
    if s % 4: return None
    N = r * r + s * s
    if isqrt(N) ** 2 == N: return None
    fac = factor(N)
    if any(p % 4 == 3 for p in fac): return None
    d = 1
    for p, e in fac.items():
        if e % 2: d *= p
    five = {p: e for p, e in fac.items() if p % 8 == 5}
    if any(e % 2 for e in five.values()): return None                      # (E1) fails: c is not Selmer (Theorem 1)
    if any(legendre(d, p) != 1 for p in five): return None                 # (E2) fails
    law = 'Theorem B' if not five else "Theorem B′"
    sq = 1
    for p, e in fac.items():
        if p % 8 == 1: sq *= quartic_two(p) ** e
    sg = (-1) ** ((s // 4 + sum(e // 2 for e in five.values())) % 2)
    return law, sq, sg, s, fac


def fmt_fac(fac):
    return '·'.join('%d^%d' % (p, e) if e > 1 else str(p) for p, e in sorted(fac.items()))


def census_pairs():
    t = open(os.path.join(ROOT, 'MagicSquareOfSquares', 'G1Census1000.lean'), encoding='utf-8').read()
    ps = [tuple(map(int, x)) for x in re.findall(r'\((\d+), (\d+)\)', t)]
    assert len(ps) == 425 and len(set(ps)) == 425, 'expected the 425 census pairs'
    return sorted(ps)


def census_table():
    rows = {}
    for line in open(os.path.join(ROOT, 'docs', 'CENSUS_TABLE.md'), encoding='utf-8'):
        c = [x.strip() for x in line.strip().split('|')[1:-1]]
        if len(c) >= 9 and c[1].isdigit() and c[2].isdigit():
            rows[(int(c[1]), int(c[2]))] = (c[4], c[8])
    return rows


def build(pairs, table, flip=None):
    census = set(pairs)
    out = []
    for (m, n) in pairs:
        if m % 2 and n % 2:
            res = odd_member_law(m, n); via = 'direct'; odd = (m, n)
        else:
            if (m * n) % 4: continue                                            # (P2) fails for the odd partner's c
            odd = (m + n, m - n); res = odd_member_law(*odd); via = 'partner %d:%d' % odd
        if res is None: continue
        law, sq, sg, s, fac = res
        if flip == (m, n): sq = -sq
        if sq != sg:
            raise SystemExit('quartic-symbol sign and Gauss sign differ at %d:%d' % (m, n))
        if sq != -1: continue
        a, b = (odd[0] + odd[1]) // 2, (odd[0] - odd[1]) // 2
        op = (max(a, b), min(a, b))
        partner = op if via == 'direct' else odd
        cor = 'Corollary 2' if via == 'direct' else 'Corollary 4'
        meth, tier = table.get((m, n), ('?', '?'))
        out.append([str(m), str(n), 'odd' if via == 'direct' else 'opposite parity', law, cor,
                    '%d:%d' % partner, 'yes' if partner in census else 'no', str(s), fmt_fac(fac), '−1', meth, tier])
    return out


HEADER = ['m', 'n', 'parity', 'law', 'corollary', 'partner', 'partner in census', 's (even of the OP member)',
          'N = (odd m² + odd n²)/2', '<c, s0> (quartic = Gauss)', 'census closure (CENSUS_TABLE.md method)', 'census tier']
PREAMBLE = ('# Written with Claude (an AI model), 6 December 2026 (UTC), by INT31 (release 0.9.1); generated by '
            'check_second_routes.py --write. Second routes only (Theorems B, B′ and Corollary 4, tier C since 7 December '
            '2026, written proofs checked by separate AI reviews): every pair is '
            'closed already by the census; no count changes.\n')


def render(rows):
    return PREAMBLE + '\t'.join(HEADER) + '\n' + ''.join('\t'.join(r) + '\n' for r in rows)


def main():
    pairs, table = census_pairs(), census_table()
    rows = build(pairs, table)
    text = render(rows)
    nodd = sum(r[2] == 'odd' for r in rows); nop = len(rows) - nodd
    nb = sum(r[3] == 'Theorem B' for r in rows)
    summary = '%d census pairs (%d odd, %d opposite parity; %d by Theorem B, %d by Theorem B′), each closed already' % (
        len(rows), nodd, nop, nb, len(rows) - nb)
    if '--write' in sys.argv:
        open(TSV, 'w', encoding='utf-8').write(text)
        print('wrote', os.path.relpath(TSV, ROOT) + ':', summary); return 0
    if '--selftest' in sys.argv:
        caught = 0
        try:
            build(pairs, table, flip=(377, 337)); print('flipped quartic sign at 377:337: NOT caught')
        except SystemExit:
            caught += 1; print('flipped quartic sign at 377:337: caught')
        committed = open(TSV, encoding='utf-8').read()
        dropped = render(rows[1:])
        caught += dropped != committed; print('a dropped row:', 'caught' if dropped != committed else 'NOT caught')
        r2 = [list(r) for r in rows]; r2[0][3] = "Theorem B′" if r2[0][3] == 'Theorem B' else 'Theorem B'
        caught += render(r2) != committed; print('a wrong law:', 'caught' if render(r2) != committed else 'NOT caught')
        ok = caught == 3
        print('selftest:', 'OK (3 of 3 planted faults refused)' if ok else 'FAILED')
        return 0 if ok else 1
    committed = open(TSV, encoding='utf-8').read() if os.path.exists(TSV) else ''
    if committed != text:
        print('check_second_routes: FAILED: census_second_routes.tsv differs from the recomputation (--write to see)')
        return 1
    print('check_second_routes: OK (%s)' % summary)
    return 0


if __name__ == '__main__':
    sys.exit(main())
