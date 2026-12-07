#!/usr/bin/env python3
"""Written with Claude (an AI model) for this project (release 0.9.0, after the reviews REV09-N and REV09-B; the counts of
release 0.9.1, LR78's 60 rows, by INT33; since the README's rewrite in 0.9.1 (POL) it reads the README and the five
documents its long sections moved to).

The README's numbers check: each number below is read from the page that states it and compared with the file it
comes from. check_counts.py checks the census triple (425 listed, 425 closed, 0 open), census_table.py
docs/CENSUS_TABLE.md, lean_theorems.py --check the theorem count and check_tiers.py the tiers; this script checks the
numbers below. Pages (since 0.9.1; until then all of them were sections of README.md):

  README.md        the first screen: 425 ratios, 293 (tier A) and 132 (tier B), in the sentence and next to the tier
                   badges: scripts/checks/check_counts_data.json; the 256 singular points and exceptional curves:
                   LEDGER.md's row "Theorem G1E"; the 128 conics and the 16 curves of genus 1: G1E's P5 output
                   special_lines.txt; the density 0.5210 of Theorems P, P', P'': their LEDGER.md row
  experiments/curves_on_the_surface/README.md (the README's section "Written proofs about the surface")
                   G1E: 13 special lines, 16, 256, 128 (special_lines.txt, LEDGER); 544 specialisations and 27184
                   (gen_check.txt, gen_modp.txt); 1977 lines (lines_1977.txt); M3-12: 256 and 128 (as above)
  docs/LEAN_RESULTS.md (the README's Lean table)
                   127 and 155 theorems (the M3-12 Lean modules, counted by lean_theorems.py's parser); 144 = 125 + 19,
                   99 and 26 (check_counts_data.json and the ratios lists of lean_rank/LeanRank/CensusRowsB*.lean)
  experiments/census/README.md (the README's census section and "Not proved here")
                   the heading's 293 / 132; the methods line (425 listed, 425 closed, 0 open; 268, 122 + 18, 6, 2 and
                   9, which add to 425; 293 of the 425, 132); the nine Lean closures and their ratios, in the order of
                   the owner's decisions; the earlier counts 416 / 9, 422 / 3, 418 / 7; the 60 rows of 0.9.1 (60 and
                   233 / 192 until 0.9.0); the 132 computation-only closures (all check_counts_data.json); 60 / 18 / 78
                   rank-0 rows and the 18 computation-only rank-0 rows (closing_curves_192.tsv, check_counts_data.json);
                   the 8 pairs of Fisher's Theta_4 (of the 132) (docs/CENSUS_TABLE.md rows that name it); the three of
                   them also closed by four points with PARI's bound 3 (scripts/census/g1_full/dm4_log.jsonl); 28
                   supports (check_counts_data.json); 3,212 of 3,234 and 176 of 182 (census_extended.txt)
  docs/RESULTS_INDEX.md (the README's section "Tier C since release 0.9.0")
                   seven items (LEDGER's section "Tier promotions of 0.9.0"); 39 atoms in 20 classes (its Lemma F row)
  experiments/fibre_arithmetic_and_selmer/README.md (the README's section on the forced class; checked since 0.9.1,
                   closing the gap that INT31b noted after the referee REF091, item 25)
                   0.4533, 0.4765, 0.5210 (LEDGER's row "Theorems P, P', P''"); 155 digits (its row "Theorem B");
                   93.5% of 340 (its row "The recount by partner classes"); 71 census pairs with a second route
                   (forced_class/census_second_routes.tsv, itself checked by check_second_routes.py)

A number a page gives that its source does not give, or a sentence the script cannot find, fails.
Usage (from anywhere): python3 -I -B scripts/checks/check_readme_numbers.py [--selftest]
Plain Python 3, no packages.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
G1C = 'experiments/curves_on_the_surface/genus1_classification'
# the pages (0.9.1: the README's long sections moved to the last five)
README, CURVES, LEANR = 'README.md', 'experiments/curves_on_the_surface/README.md', 'docs/LEAN_RESULTS.md'
CENSUS, RIDX, FIBRE = 'experiments/census/README.md', 'docs/RESULTS_INDEX.md', 'experiments/fibre_arithmetic_and_selmer/README.md'
PAGES = [README, CURVES, LEANR, CENSUS, RIDX, FIBRE]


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
    E['lean_qf78'] = D['breakdown']['lean_qf78']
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
    # 0.9.1 (POL): the forced class (LEDGER's section "The forced Cassels–Tate class" and the second-routes table)
    fc = led[led.index('## The forced Cassels–Tate class'):]
    fc = fc[:fc.index('\n## ', 5)]
    pm = re.search(r'\| \*\*Theorems P, P′, P″ \(forced class\)\.\*\*.*?= (0\.\d+)` among tier-A partner classes; `(0\.\d+)` with B′, `(0\.\d+)` with Theorem OP', fc)
    E['kB'], E['kBp'], E['kOP'] = (pm.group(1), pm.group(2), pm.group(3)) if pm else (None, None, None)
    qm = re.search(r'\| \*\*Theorem B \(forced class\), with.*?norm `q` \((\d+) digits\)', fc)
    E['q_digits'] = int(qm.group(1)) if qm else None
    rm = re.search(r'\| \*\*The recount by partner classes \(computed\)\.\*\* Of (\d+) sampled .*?, (\d+) close \((\d+\.\d)%', fc)
    E['recount_n'], E['recount_pct'] = (int(rm.group(1)), rm.group(3)) if rm else (None, None)
    if rm and f'{100 * int(rm.group(2)) / int(rm.group(1)):.1f}' != rm.group(3):
        E['recount_pct'] = None
    sr = [l for l in rd('experiments/fibre_arithmetic_and_selmer/forced_class/census_second_routes.tsv').split('\n')
          if l and not l.startswith('#') and not l.startswith('m\t')]
    E['second_routes'] = len(sr)
    return E


WORDS = {'seven': 7, 'eight': 8, 'nine': 9, 'six': 6, 'five': 5, 'three': 3}


def num(x):
    x = x.replace(',', '')
    return WORDS[x.lower()] if x.lower() in WORDS else int(x)


def pairs(x):
    return sorted((int(a), int(b)) for a, b in re.findall(r'\((\d+),\s*(\d+)\)', x))


# (id, regex on the flattened README, [(group, key or callable)])
CHECKS = [
    ('first screen: 425 / 293 / 132', r'Congruences leave (\d+) ratios with `m ≤ 1000`, and all (\d+) are excluded(?: .*?)?: (\d+) by proofs checked by the Lean kernel \(tier A\), (\d+) by computer algebra \(tier B\)',
     [(1, 'listed'), (2, 'listed'), (3, 'lean'), (4, 'comp')]),
    # 0.9.1 (POL): the tier badges of the census row, and the density of Theorems P, P', P''
    ('first screen: the census badges', r'!\[tier A\]\([^)]*\) (\d+) · !\[tier B\]\([^)]*\) (\d+) \|', [(1, 'lean'), (2, 'comp')]),
    ('first screen: Theorems P', r'that Theorems B, B′ and OP exclude have density (0\.\d+) among all such classes', [(('str', 1), 'kOP')]),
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
    # 0.9.1 (INT33): the 60 rows of LR78's batches moved to Lean; the 18 L-value rows are the computation-only rank-0 rows
    ('census: the 60 rows of 0.9.1', r'The (\d+) rows of release 0\.9\.1 \(LR78\'s 4-descents, review REV-LR78\): the (\d+) census pairs .*? moved from "computation only" to "Lean" \((\d+) / (\d+) until 0\.9\.0\)',
     [(1, 'lean_qf78'), (2, 'lean_qf78'), (2, 'rank0_ellrank'), (3, lambda E: E['lean'] - E['lean_qf78']), (4, lambda E: E['comp'] + E['lean_qf78'])]),
    ('census: the rank-0 rows', r'each of the (\d+) rank-0 rows closed by `ellrank` \(since 0\.9\.1 also excluded in Lean, by 4-descents\) is PARI\'s answer \(class B in `docs/OUTPUTS\.md`\); the other (\d+) of the (\d+) rank-0 rows of release 0\.9\.0, the (\d+) computation-only rank-0 rows of today, are closed by `L\(E,1\) ≠ 0`',
     [(1, 'rank0_ellrank'), (2, 'rank0_lvalue'), (3, lambda E: E['rank0_ellrank'] + E['rank0_lvalue']), (4, 'rank0_comp'), (4, 'rank0_lvalue')]),
    ('not proved: the Theta_4 pairs', r'For (\w+) of the 132, PARI\'s upper rank bound is 3\. The bound 1 that the closure needs comes from either of two independent inputs and from no other source: Magma\'s `TwoPowerIsogenyDescentRankBound` \(closed-source; run on the public calculator\), or Fisher\'s `Θ₄` argument \(tier C\): ((?:\(\d+,\d+\)(?:, )?)+)\.',
     [(1, lambda E: len(E['theta4'])), ('pairs2', 'theta4')]),
    ('not proved: the four-point three', r'(\w+) of them, ((?:\(\d+,\d+\)(?:,? (?:and )?)?)+), are also closed by the four-point argument with PARI\'s bound 3',
     [(1, lambda E: len(E['four_pt3'])), ('pairs2', 'four_pt3')]),
    ('not proved: seven squares', r'for `k, l ≤ 6`, (\d+) supports are left', [(1, 'supports')]),
    ('not proved: the extended table', r'rank 0 on ([\d,]+) of ([\d,]+) curves, rank 1 with saturation at primes ≤ 2000 on (\d+) of (\d+)',
     [(1, 'ext_r0_ok'), (2, 'ext_r0_all'), (3, 'ext_r1_ok'), (4, 'ext_r1_active')]),
    ('0.9.0: the promotions', r'(\w+) items of the research of 1–4 December 2026 have written proofs', [(1, 'promotions')]),
    ('0.9.0: Lemma F', r'Lemma F \(the Jacobian of the genus-49 edge-ratio curve (?:splits into|is isogenous to a product of) (\d+) (?:pieces|atoms) in (\d+)',
     [(1, 'lf_atoms'), (2, 'lf_classes')]),
    # 0.9.1 (POL): the forced class, the README's section until 0.9.1, now in the fibre-arithmetic topic README
    ('forced class: the densities', r'have density (0\.\d+) among all such classes \((0\.\d+) and (0\.\d+) with two further sign laws\)',
     [(('str', 1), 'kB'), (('str', 2), 'kBp'), (('str', 3), 'kOP')]),
    ('forced class: the Gaussian prime', r'built from one Gaussian prime whose norm has (\d+) digits', [(1, 'q_digits')]),
    ('forced class: the recount', r'(\d+\.\d)% of (\d+) sampled such classes close', [(('str', 1), 'recount_pct'), (2, 'recount_n')]),
    ('forced class: the second routes', r'These give a second route to (\d+) census pairs', [(1, 'second_routes')]),
]


def page(cid):
    """The page that states the sentence of check `cid` (0.9.1: the README's long sections moved)."""
    for pre, pg in (('first screen', README), ('G1E', CURVES), ('M3-12', CURVES), ('tier A', LEANR), ('census', CENSUS),
                    ('not proved', CENSUS), ('0.9.0', RIDX), ('forced class', FIBRE)):
        if cid.startswith(pre):
            return pg
    raise KeyError(cid)


def texts():
    return {pg: rd(pg) for pg in PAGES}


def check(T, E):
    """T: page -> text. Every check's sentence is looked for in its own page."""
    flats = {pg: flat(t) for pg, t in T.items()}
    errors = []
    for cid, rx, tests in CHECKS:
        m = re.search(rx, flats[page(cid)])
        if not m:
            errors.append(f'{cid}: the sentence was not found in {page(cid)}'); continue
        for g, key in tests:
            want = key(E) if callable(key) else E[key]
            if g == 'pairs2':
                got = pairs(m.group(2))
            elif isinstance(g, tuple) and g[0] == 'str':     # a decimal, compared as written
                got = m.group(g[1])
            elif isinstance(g, tuple):                     # ('pairs', group): a list of ratios
                got = pairs(m.group(g[1]))
            else:
                got = num(m.group(g))
            if got != want:
                errors.append(f'{cid}: {page(cid)} says {got}, its source gives {want}')
    return errors


def selftest(E):
    good = texts()
    if check(good, E):
        print('selftest: the pages themselves fail; the controls mean nothing'); return False
    plants = [(README, '293 by proofs', '292 by proofs'), (README, '132 by computer', '131 by computer'),
              (README, '256 singular points', '255 singular points'), (README, '128 conics and 16', '126 conics and 16'),
              (README, ') 293 · ', ') 292 · '), (README, 'have density 0.5210', 'have density 0.5209'),
              (CENSUS, 'For 8 of the 132', 'For 7 of the 132'), (CENSUS, '3,212 of 3,234', '3,211 of 3,234'),
              (CURVES, 'both sides are 27184', 'both sides are 27183'), (CURVES, 'run on 1977 lines', 'run on 1976 lines'),
              (CENSUS, '(760,39), (799,721)', '(760,39), (799,720)'), (CENSUS, '176 of 182', '177 of 182'),
              (CENSUS, '268 by an elliptic', '267 by an elliptic'), (CENSUS, '122 + 18 by', '121 + 18 by'),
              (CENSUS, '293 of the 425', '292 of the 425'), (CENSUS, 'The nine Lean closures', 'The eight Lean closures'),
              (CENSUS, '(861,620), (609,200)', '(861,621), (609,200)'),
              (CENSUS, 'The 132 computation-only closures', 'The 131 computation-only closures'),
              (CENSUS, '(293 closures with a Lean proof', '(292 closures with a Lean proof'),
              (CENSUS, '(233 / 192 until 0.9.0)', '(233 / 191 until 0.9.0)'), (CENSUS, 'the 60 census pairs that', 'the 59 census pairs that'),
              (CENSUS, '18 computation-only rank-0 rows of today', '17 computation-only rank-0 rows of today'),
              (CENSUS, '2 by Magma', '3 by Magma'), (CENSUS, '416 closed and 9 open', '415 closed and 9 open'),
              (LEANR, '127 theorems', '128 theorems'), (RIDX, 'Seven items of the research', 'Six items of the research'),
              (FIBRE, 'density 0.4533', 'density 0.4535'), (FIBRE, 'norm has 155', 'norm has 154'),
              (FIBRE, '93.5% of 340', '93.5% of 341'), (FIBRE, 'second route to 71 census', 'second route to 70 census')]
    ok = True
    for pg, a, b in plants:
        if a not in good[pg]:
            print(f'selftest: "{a}" not in {pg}'); ok = False; continue
        bad = dict(good); bad[pg] = good[pg].replace(a, b, 1)
        caught = bool(check(bad, E))
        ok &= caught
        print(f'selftest {pg}: {a!r} -> {b!r}: {"refused" if caught else "ACCEPTED (bad)"}')
    print('selftest:', 'OK' if ok else 'FAIL')
    return ok


def main():
    E = sources()
    missing = [k for k, v in E.items() if v is None]
    if missing:
        print('check_readme_numbers: a source could not be read:', missing); sys.exit(1)
    if '--selftest' in sys.argv:
        sys.exit(0 if selftest(E) else 1)
    errors = check(texts(), E)
    for e in errors:
        print('check_readme_numbers:', e)
    if errors:
        print(f'check_readme_numbers: FAIL ({len(errors)})'); sys.exit(1)
    n = sum(len(t) for _, _, t in CHECKS)
    print(f'check_readme_numbers: OK ({len(CHECKS)} sentences of README.md and the {len(PAGES) - 1} pages its long sections moved to in 0.9.1, '
          f'{n} numbers, each equal to its source)')


if __name__ == '__main__':
    main()
