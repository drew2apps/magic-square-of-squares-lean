#!/usr/bin/env python3
"""Written with Claude (an AI model) for this project (release 0.9.0, after the reviews REV09-N and REV09-B).

The README's numbers check: each number of README.md below is read from the page and compared with the file it comes
from. check_counts.py checks the census triple (425 listed, 425 closed, 0 open), census_table.py docs/CENSUS_TABLE.md,
lean_theorems.py --check the theorem count and check_tiers.py the tiers; this script checks the numbers below (the
census section's heading, methods line and earlier counts included):

  first screen     425 ratios, 233 (tier A) and 192 (tier B): scripts/checks/check_counts_data.json; the 256 singular
                   points and exceptional curves: LEDGER.md's row "Theorem G1E"; the 128 conics and the 16 curves of
                   genus 1: G1E's P5 output special_lines.txt
  G1E section      13 special lines, 16, 256, 128 (special_lines.txt, LEDGER); 544 specialisations and 27184
                   (gen_check.txt, gen_modp.txt); 1977 lines (lines_1977.txt)
  M3-12 section    256 and 128 (as above)
  tier-A table     127 and 155 theorems (the M3-12 Lean modules, counted by lean_theorems.py's parser); 144 = 125 + 19,
                   99 and 26 (check_counts_data.json and the ratios lists of lean_rank/LeanRank/CensusRowsB*.lean)
  census section   the heading's 233 / 192; the methods line (425 listed, 425 closed, 0 open; 268, 122 + 18, 6, 2 and
                   9, which add to 425; 233 of the 425, 192); the nine Lean closures and their ratios, in the order of
                   the owner's decisions; the earlier counts 416 / 9, 422 / 3, 418 / 7; the 192 computation-only
                   closures (all check_counts_data.json); 60 / 18 / 78 rank-0 rows (closing_curves_192.tsv,
                   check_counts_data.json)
  not proved here  the 8 pairs of Fisher's Theta_4 (docs/CENSUS_TABLE.md rows that name it); the three of them also
                   closed by four points with PARI's bound 3 (scripts/census/g1_full/dm4_log.jsonl); 28 supports
                   (check_counts_data.json); 3,212 of 3,234 and 176 of 182 (census_extended.txt)
  0.9.0 section    seven items (LEDGER's section "Tier promotions of 0.9.0"); 39 atoms in 20 classes (its Lemma F row)

A number the README gives that its source does not give, or a sentence the script cannot find, fails.
Usage (from anywhere): python3 -I -B scripts/checks/check_readme_numbers.py [--selftest]
Plain Python 3, no packages.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
G1C = 'experiments/curves_on_the_surface/genus1_classification'


def rd(rel):
    return open(os.path.join(ROOT, rel), encoding='utf-8').read()


def flat(text):
    return re.sub(r'\s+', ' ', text.replace('**', ''))


def sources():
    """Every expected value, read from its source file."""
    D = json.loads(rd('scripts/checks/check_counts_data.json'))
    E = {}
    E['listed'] = D['census']['listed']
    E['lean'] = D['breakdown']['lean']
    E['comp'] = D['breakdown']['computation_only']
    E['rows_new'] = D['breakdown']['lean_census_rows']
    E['rows_cd'] = D['breakdown']['census_rows_also_cover_descent']
    E['rank0_comp'] = D['breakdown']['computation_only_by_method']['rank0']
    E['supports'] = D['seven_squares_residual']['supports']
    E['closed'] = D['census']['closed']
    E['open'] = D['census']['open']
    E['nine'] = len(D['closed_by_lean_run16']) + len(D['closed_by_lean_run17']) + len(D['closed_by_lean_run17_three'])
    for k in ('run16', 'run17', 'run17_three'):
        E['pairs_' + k] = sorted(tuple(p) for p in D['closed_by_lean_' + k])
    for k in ('rank0', 'dm_three_curves', 'sigma18', 'four_point', 'two_cover'):
        E['tb_' + k] = D['tier_b_rows'][k]
    for k in ('release_0_7_0', 'run_16', 'run_17_four'):
        E[k + '_closed'], E[k + '_open'] = D['census'][k]['closed'], D['census'][k]['open']
    led = rd('LEDGER.md')
    m = re.search(r'\| \*\*Theorem G1E\.\*\*.*?the curves of genus 0 are exactly the (\d+) exceptional curves and the (\d+) conics', led)
    E['nodes'] = int(m.group(1)) if m else None
    sl = rd(G1C + '/special_lines.txt')
    lines = [l for l in sl.split('\n') if re.match(r'^(cell \(|alpha|beta)', l)]
    E['special_lines'] = len(lines)
    comp = {l.split('  ')[0].strip(): (int(re.search(r'components\s+(\d+)', l).group(1)), int(re.search(r'genus (\d+)', l).group(1)))
            for l in lines}
    E['genus1'] = sum(c for c, g in comp.values() if g == 1)
    E['conics'] = sum(c for c, g in comp.values() if g == 0)
    gc = rd(G1C + '/gen_check.txt')
    E['specs'] = max(int(x) for x in re.findall(r'specialisations\s+(\d+)', gc))
    E['lower_sum'] = int(re.search(r'sum of generic lower bounds: (\d+)', gc).group(1))
    E['D_p'] = int(re.search(r'homogeneous gcd degree D_p = (\d+)', rd(G1C + '/gen_modp.txt')).group(1))
    E['lines_1977'] = sum(1 for l in rd(G1C + '/lines_1977.txt').split('\n') if re.match(r'^\d+ ', l))
    sys.path.insert(0, os.path.join(ROOT, 'scripts', 'tools'))
    import lean_theorems as lt
    def ncount(mods):
        return sum(len(lt.parse_file(os.path.join(ROOT, 'lean_rank', 'LeanRank', m + '.lean'), m)) for m in mods)
    E['m3_first'] = ncount(['M3Identities', 'M3Finite', 'M3Rank'])
    E['m3_second'] = ncount(['M3K14Up', 'M3K14R1', 'M3K14Web', 'M3K14Misc', 'M3K14Kummer', 'M3K14Square'])
    crt = rd('lean_rank/LeanRank/CensusRows.lean')
    allrows = []
    for mod in re.findall(r'^import (LeanRank\.CensusRowsB\d+)$', crt, re.M):
        t = rd(os.path.join('lean_rank', *mod.split('.')) + '.lean')
        mm = re.search(r'def ratios\s*:\s*List \([^)]*\)\s*:=\s*\[(.*?)\]', t, re.S)
        allrows += re.findall(r'\((\d+),\s*(\d+)\)', mm.group(1)) if mm else []
    E['rows_all'] = len(allrows)
    E['rows_partners'] = sum(1 for a, b in allrows if int(a) > 1000)
    cc = [l.split('\t') for l in rd('scripts/census/g1_full/closing_curves_192.tsv').split('\n') if l and not l.startswith('#') and not l.startswith('row\t')]
    E['rank0_ellrank'] = len({(r[1], r[2]) for r in cc if r[3] == 'rank 0 (ellrank)'})
    E['rank0_lvalue'] = len({(r[1], r[2]) for r in cc if r[3] == 'rank 0 (L-value)'})
    ct = rd('docs/CENSUS_TABLE.md')
    E['theta4'] = sorted((int(m), int(n)) for m, n in re.findall(r'^\| \d+ \| (\d+) \| (\d+) \|.*Θ₄', ct, re.M))
    dm4 = [json.loads(l) for l in rd('scripts/census/g1_full/dm4_log.jsonl').split('\n') if l.strip().startswith('{')]
    E['four_pt3'] = sorted(tuple(r['pair']) for r in dm4 if r['rank_bounds'][1] == 3 and r['status'] == 'closed'
                           and tuple(r['pair']) in set(E['theta4']))
    ce = rd('experiments/census_extended/extended_table/census_extended.txt')
    cur = re.findall(r'^\s+(\S+) (rank0|rank1gen) (\S+): (\d+)$', ce, re.M)
    E['ext_r0_ok'] = sum(int(n) for _, c, v, n in cur if c == 'rank0' and v == 'rank0')
    E['ext_r0_all'] = sum(int(n) for _, c, v, n in cur if c == 'rank0')
    E['ext_r1_ok'] = sum(int(n) for _, c, v, n in cur if c == 'rank1gen' and v == 'rank1')
    E['ext_r1_active'] = sum(int(n) for _, c, v, n in cur if c == 'rank1gen' and v != 'retired')
    sec = led[led.index('## Tier promotions of 0.9.0'):]
    sec = sec[:sec.index('\n## ', 5)]
    E['promotions'] = sum(1 for l in sec.split('\n') if l.startswith('| **'))
    lf = re.search(r'\| \*\*Lemma F \(R-085-LEMMAF\)\*\*.*?(\d+) atoms in (\d+) isotypic classes', sec)
    E['lf_atoms'], E['lf_classes'] = (int(lf.group(1)), int(lf.group(2))) if lf else (None, None)
    return E


WORDS = {'seven': 7, 'eight': 8, 'nine': 9, 'six': 6, 'five': 5, 'three': 3}


def num(x):
    x = x.replace(',', '')
    return WORDS[x.lower()] if x.lower() in WORDS else int(x)


def pairs(x):
    return sorted((int(a), int(b)) for a, b in re.findall(r'\((\d+),\s*(\d+)\)', x))


# (id, regex on the flattened README, [(group, key or callable)])
CHECKS = [
    ('first screen: 425 / 233 / 192', r'Congruences leave (\d+) ratios with `m ≤ 1000`, and all (\d+) are excluded .*?: (\d+) by proofs checked by the Lean kernel \(tier A\), (\d+) by computer algebra \(tier B\)',
     [(1, 'listed'), (2, 'listed'), (3, 'lean'), (4, 'comp')]),
    ('first screen: the surface', r'a surface with (\d+) singular points; on its resolution the only curves of geometric genus 0 or 1 are the (\d+) exceptional curves over those points, (\d+) conics and (\d+) curves of genus 1',
     [(1, 'nodes'), (2, 'nodes'), (3, 'conics'), (4, 'genus1')]),
    ('G1E: statement', r'maps to a point or to one of (\d+) special lines of the plane\. So the (\d+) curves over the centre line are the only curves of genus 1, and the (\d+) exceptional curves and the (\d+) conics are the only curves of geometric genus 0',
     [(1, 'special_lines'), (2, 'genus1'), (3, 'nodes'), (4, 'conics')]),
    ('G1E: the certificate', r'Newton-polygon lower bounds at (\d+) specialisations against one gcd modulo a prime, used only as an upper bound; both sides are (\d+)',
     [(1, 'specs'), (2, 'lower_sum'), (2, 'D_p')]),
    ('G1E: the 1977 lines', r'The per-line certificate was run on (\d+) lines', [(1, 'lines_1977')]),
    ('M3-12: genus 0', r'are exactly the (\d+) exceptional curves and the (\d+) conics of the locus with three distinct entries',
     [(1, 'nodes'), (2, 'conics')]),
    ('tier A: the M3-12 Lean, first pass', r'(\d+) theorems \(`table1_ranks`', [(1, 'm3_first')]),
    ('tier A: the M3-12 Lean, second pass', r'(\d+) theorems \(`isMagic_iff`', [(1, 'm3_second')]),
    ('tier A: the 144 rows', r'one of (\d+) listed edge ratios: (\d+) census pairs closed in tier B by an elliptic curve of rank 0 \((\d+) of them had no Lean proof before; the other (\d+) are in the cover-descent table above\) and (\d+) partners with `m > 1000`',
     [(1, 'rows_all'), (2, lambda E: E['rows_new'] + E['rows_cd']), (3, 'rows_new'), (4, 'rows_cd'), (5, 'rows_partners'),
      (1, lambda E: E['rows_new'] + E['rows_cd'] + E['rows_partners'])]),
    ('census: the heading', r'## The census of edge ratios `m ≤ 1000` \((\d+) closures with a Lean proof, tier A; (\d+) by computation only, tier B\)',
     [(1, 'lean'), (2, 'comp')]),
    ('census: the methods', r'(\d+) listed, (\d+) closed, (\d+) open\. Of the (\d+): (\d+) by an elliptic curve of rank 0; (\d+) \+ (\d+) by Demjanenko–Manin; (\d+) by four points on a curve of rank 2 or 3; (\d+) by Magma\'s two-cover descent; (\d+) in Lean, end to end\. (\d+) of the (\d+) have a Lean proof; (\d+) rest on',
     [(1, 'listed'), (2, 'closed'), (3, 'open'), (4, 'listed'), (5, 'tb_rank0'), (6, 'tb_dm_three_curves'), (7, 'tb_sigma18'),
      (8, 'tb_four_point'), (9, 'tb_two_cover'), (10, 'nine'), (11, 'lean'), (12, 'listed'), (13, 'comp'),
      (4, lambda E: E['tb_rank0'] + E['tb_dm_three_curves'] + E['tb_sigma18'] + E['tb_four_point'] + E['tb_two_cover'] + E['nine'])]),
    ('census: the earlier counts', r'gives (\d+) closed and (\d+) open, as in release 0\.7\.0 \((\d+) and (\d+), (\d+) and (\d+) at the intermediate steps\)',
     [(1, 'release_0_7_0_closed'), (2, 'release_0_7_0_open'), (3, 'run_17_four_closed'), (4, 'run_17_four_open'), (5, 'run_16_closed'), (6, 'run_16_open')]),
    ('census: the nine Lean closures', r'The (\w+) Lean closures are theorems with no unproved hypothesis\. .*? for ((?:\(\d+,\d+\)(?:, )?)+), then ((?:\(\d+,\d+\)(?:, )?)+), then ((?:\(\d+,\d+\)(?:, )?)+) \(',
     [(1, 'nine'), (('pairs', 2), 'pairs_run16'), (('pairs', 3), 'pairs_run17'), (('pairs', 4), 'pairs_run17_three')]),
    ('census: the 192', r'The (\d+) computation-only closures each have their closing curve', [(1, 'comp')]),
    ('census: the rank-0 rows', r'each of the (\d+) rank-0 rows closed by `ellrank` \(the other (\d+) of the (\d+) computation-only rank-0 rows are closed by `L\(E,1\) ≠ 0`\)',
     [(1, 'rank0_ellrank'), (2, 'rank0_lvalue'), (3, 'rank0_comp'), (3, lambda E: E['rank0_ellrank'] + E['rank0_lvalue'])]),
    ('not proved: the Theta_4 pairs', r'For (\w+) of the 192, PARI\'s upper rank bound is 3\. The bound 1 that the closure needs comes from either of two independent inputs and from no other source: Magma\'s `TwoPowerIsogenyDescentRankBound` \(closed-source; run on the public calculator\), or Fisher\'s `Θ₄` argument \(tier C\): ((?:\(\d+,\d+\)(?:, )?)+)\.',
     [(1, lambda E: len(E['theta4'])), ('pairs2', 'theta4')]),
    ('not proved: the four-point three', r'(\w+) of them, ((?:\(\d+,\d+\)(?:,? (?:and )?)?)+), are also closed by the four-point argument with PARI\'s bound 3',
     [(1, lambda E: len(E['four_pt3'])), ('pairs2', 'four_pt3')]),
    ('not proved: seven squares', r'for `k, l ≤ 6`, (\d+) supports are left', [(1, 'supports')]),
    ('not proved: the extended table', r'rank 0 on ([\d,]+) of ([\d,]+) curves, rank 1 with saturation at primes ≤ 2000 on (\d+) of (\d+)',
     [(1, 'ext_r0_ok'), (2, 'ext_r0_all'), (3, 'ext_r1_ok'), (4, 'ext_r1_active')]),
    ('0.9.0: the promotions', r'(\w+) items of the research of 1–4 December 2026 have written proofs', [(1, 'promotions')]),
    ('0.9.0: Lemma F', r'Lemma F \(the Jacobian of the genus-49 edge-ratio curve (?:splits into|is isogenous to a product of) (\d+) (?:pieces|atoms) in (\d+)',
     [(1, 'lf_atoms'), (2, 'lf_classes')]),
]


def check(readme_text, E):
    t = flat(readme_text)
    errors = []
    for cid, rx, tests in CHECKS:
        m = re.search(rx, t)
        if not m:
            errors.append(f'{cid}: the sentence was not found in README.md'); continue
        for g, key in tests:
            want = key(E) if callable(key) else E[key]
            if g == 'pairs2':
                got = pairs(m.group(2))
            elif isinstance(g, tuple):                     # ('pairs', group): a list of ratios
                got = pairs(m.group(g[1]))
            else:
                got = num(m.group(g))
            if got != want:
                errors.append(f'{cid}: README.md says {got}, its source gives {want}')
    return errors


def selftest(E):
    good = rd('README.md')
    if check(good, E):
        print('selftest: the README itself fails; the controls mean nothing'); return False
    plants = [('233 by proofs', '232 by proofs'), ('192 by computer', '191 by computer'), ('256 singular points', '255 singular points'),
              ('128 conics and 16', '126 conics and 16'), ('For 8 of the 192', 'For 7 of the 192'), ('3,212 of 3,234', '3,211 of 3,234'),
              ('both sides are 27184', 'both sides are 27183'), ('run on 1977 lines', 'run on 1976 lines'),
              ('(760,39), (799,721)', '(760,39), (799,720)'), ('176 of 182', '177 of 182'),
              ('268 by an elliptic', '267 by an elliptic'), ('122 + 18 by', '121 + 18 by'), ('233 of the 425', '232 of the 425'), ('The nine Lean closures', 'The eight Lean closures'), ('(861,620), (609,200)', '(861,621), (609,200)'),
              ('The 192 computation-only closures', 'The 191 computation-only closures'),
              ('(233 closures with a Lean proof', '(232 closures with a Lean proof'), ('2 by Magma', '3 by Magma'), ('416 closed and 9 open', '415 closed and 9 open')]
    ok = True
    for a, b in plants:
        if a not in good:
            print(f'selftest: "{a}" not in README.md'); ok = False; continue
        caught = bool(check(good.replace(a, b, 1), E))
        ok &= caught
        print(f'selftest {a!r} -> {b!r}: {"refused" if caught else "ACCEPTED (bad)"}')
    print('selftest:', 'OK' if ok else 'FAIL')
    return ok


def main():
    E = sources()
    missing = [k for k, v in E.items() if v is None]
    if missing:
        print('check_readme_numbers: a source could not be read:', missing); sys.exit(1)
    if '--selftest' in sys.argv:
        sys.exit(0 if selftest(E) else 1)
    errors = check(rd('README.md'), E)
    for e in errors:
        print('check_readme_numbers:', e)
    if errors:
        print(f'check_readme_numbers: FAIL ({len(errors)})'); sys.exit(1)
    n = sum(len(t) for _, _, t in CHECKS)
    print(f'check_readme_numbers: OK ({len(CHECKS)} sentences of README.md, {n} numbers, each equal to its source)')


if __name__ == '__main__':
    main()
