#!/usr/bin/env python3
"""Written by an AI model (x9k, run 18), not read by a person.

The consolidated table of the extended census (experiment, not counted): every ratio m : n with 1000 < m <= 11000
that passes the congruences (experiments/census_extended/census_3000_11000/table/CENSUS_TABLE_1000_11000.tsv) and every ratio of the two
degenerate types with 11000 < m <= 14000 (experiments/census_extended/stress_test_and_degenerate_types/g3/CENSUS_TABLE_G3.tsv), with
  the closing step and its label as committed (unchanged),
  the closing curve(s) (curves.tsv, rebuilt by inventory.py),
  the second program of run 18 (the public Magma calculator; every request and answer verbatim in magma_x9k_raw.txt),
  the conditions before and the conditions that remain.
Bookkeeping only: it reads committed files and runs no curve computation.

  python3 -I -B build_table.py            check: rebuild everything, compare with CENSUS_EXTENDED.tsv,
                                          census_extended.txt and curves.tsv (exit 1 on a difference)
  python3 -I -B build_table.py --write    rewrite them
  python3 -I -B build_table.py --negative forged inputs that must change the outcome (a curve result removed, a
                                          transcript line altered, a model changed): each must be caught
"""
import os, sys, json, re
from collections import Counter, OrderedDict
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get('MSS_REPO', os.path.abspath(os.path.join(HERE, '..', '..', '..')))
F0 = os.path.join(ROOT, 'experiments', 'census_extended', 'census_3000_11000', 'table', 'CENSUS_TABLE_1000_11000.tsv')
G3 = os.path.join(ROOT, 'experiments', 'census_extended', 'stress_test_and_degenerate_types', 'g3', 'CENSUS_TABLE_G3.tsv')
CURVES = os.path.join(HERE, 'curves.jsonl')
RAW = os.path.join(HERE, 'magma_x9k_raw.txt')
OTHER = os.path.join(HERE, 'other_closures.json')      # closures by other experiments (h7) named in the table
WRITE = '--write' in sys.argv
TORS = os.path.join(HERE, 'torsion_check.txt')           # torsion_check.py (PARI): the torsion step for curves 1470, 1548

# closures of rows open in the committed tables (or resting on a numerical L-value) by other experiments, and the
# run-18 case-split routes; written to other_closures.json by --write and compared with it otherwise
_R1 = ('X9 case-split second descent at the twice-square partner %s (routes.py, verify_eq.py, close_all.py, unchanged; five-class '
       'step 3 by scripts/census/second_descent/indep_class.py: only the two degenerate tuples) with rank 0 of every closing curve by '
       "Magma's descent (one program, tier D): %s")
_H7 = ("phantoms_and_survivor_hunt/h7 (run 7): F4's Demjanenko-Manin chain on g4*K with rank 1 computed exactly by the complete 2-descent with "
       'the Cassels-Tate pairing (rank_second.py), reviewed by z7; not rechecked in run 18')
_CHAIN = "the chain's steps as for X9's 18 ratios (step 3 here by one program, step 8 by verify_eq.py only%s); not reviewed"
OTHER_CLOSURES = {
    '11165,7548': dict(second=_R1 % ('(18713,3617)', 'MordellWeilShaInformation, 2-descent and Cassels-Tate, on the curves of '
                                     'quartic 1235 (t = 0) and 1346 (t = inf), d = 3617, twist -1 (x9k_76, x9k_77; routes/ct_curves_18713.json)'),
                       remaining=_CHAIN % '; PARI finds roots and torsion over Q(i)' + '; rank 0 needs the Cassels-Tate pairing (no plain 2-descent certificate)'),
    '12204,9853': dict(second=_R1 % ('(22057,2351)', 'TwoPowerIsogenyDescentRankBound 0 on every bound-0 curve of quartics +45 (t = 0) '
                                     'and +15 (t = inf), d = 4702, twist -1, and of +26/+36 (x9k_74; routes/route_curves.json)'),
                       remaining=_CHAIN % ''),
    '13899,1180': dict(second=_R1 % ('(15079,12719)', '#TwoSelmerGroup = #E[2] or TwoPowerIsogenyDescentRankBound 0 on every bound-0 curve '
                                     'of quartics 1235/1345/1236/1346 and +16/+26/+36/+46 (x9k_73, x9k_74; routes/route_curves.json); '
                                     'full 2-torsion curves among them'),
                       remaining=_CHAIN % ''),
    '12201,7360': dict(second=_H7, remaining='as h7 states (tier D); not rechecked here'),
    '13348,3795': dict(second=_H7, remaining='as h7 states (tier D); not rechecked here'),
    '12703,2767': dict(second='through its partner (7735,4968), excluded in ' + _H7, remaining='as h7 states (tier D); not rechecked here'),
    '7735,4968': dict(second=_H7, remaining='as h7 states (tier D); not rechecked here'),
    '6881,6233': dict(second=_H7 + ' (the L-value is then not needed)', remaining='as h7 states (tier D); not rechecked here'),
    '6557,324': dict(second='through its partner (6881,6233), ' + _H7, remaining='as h7 states (tier D); not rechecked here'),
}
# rows whose committed step needs only ONE of its listed curves (the two curves of the numerical-L-value pair: either
# quotient closes the pair by global.py's rank-0 step, given rank 0 and the torsion check of torsion_check.txt)
ANY_OF = {(6557, 324), (6881, 6233)}
ISO = {**json.load(open(os.path.join(HERE, 'isoclass.json'))), **json.load(open(os.path.join(HERE, 'isoclass2.json')))}  # review refx9k

def unxml(s):
    return s.replace('&lt;', '<').replace('&gt;', '>').replace('&amp;', '&')

def parse_transcript(txt, C):
    """per-curve results from the verbatim transcript; every R(...) input line checked against curves.jsonl"""
    res = {}; problems = []
    for b in txt.split('\n=== ')[0:]:
        if '--- input\n' not in b: continue
        stamp = b.split('\n', 1)[0].lstrip('= ').strip()
        inp = b.split('--- input\n', 1)[1].split('--- response\n', 1)[0]
        out = b.split('--- response\n', 1)[1]
        mt = re.match(r'// (x9k_\d+)', inp); name = mt.group(1) if mt else '?'
        given = set()
        for m in re.finditer(r'^R\((\d+),(-?\d+),(-?\d+),(-?\d+)(?:,([-\d/]+),([-\d/]+))?\);$', inp, re.M):
            i = int(m.group(1))
            if i not in C: problems.append('%s: unknown curve id %d' % (name, i)); continue
            if C[i]['ainv'] != [0, int(m.group(2)), 0, int(m.group(3)), int(m.group(4))]:
                problems.append('%s: id %d: the model sent is not the inventory model' % (name, i)); continue
            if m.group(5) and C[i].get('gen') != [m.group(5), m.group(6)]:
                problems.append('%s: id %d: the point sent is not the inventory point' % (name, i)); continue
            given.add(i)
        for m in re.finditer(r'^RI\((\d+),(\d+),(-?\d+),(-?\d+),(-?\d+),\[([-\d,/]+)\]\);$', inp, re.M):
            i = int(m.group(1))
            if i not in C: problems.append('%s: unknown curve id %d' % (name, i)); continue
            mem = (ISO.get(str(i)) or [])
            if int(m.group(2)) >= len(mem) or mem[int(m.group(2))][0] != m.group(6).split(','):
                problems.append('%s: id %d: the isogenous model sent is not member %s of isoclass*.json' % (name, i, m.group(2))); continue
            if C[i]['ainv'] != [0, int(m.group(3)), 0, int(m.group(4)), int(m.group(5))]:
                problems.append('%s: id %d: the model sent is not the inventory model' % (name, i)); continue
            given.add(i)
        lines = [unxml(x) for x in re.findall(r'<line>(.*?)</line>', out, re.S)]
        joined, cur = [], ''
        for x in lines:
            if x.endswith('\\'): cur += x[:-1]; continue
            joined.append(cur + x); cur = ''
        if cur: joined.append(cur)
        # a result may wrap onto the next line(s) (long lists): glue lines that do not start a new record
        recs, cur = [], None
        # an 'Analytic rank' line inside a MordellWeilShaInformation block marks its M record (L-value based)
        blk = None; analytic = set()
        for x in joined:
            mm = re.match(r'^(?:MI|MS) (\d+)', x)
            if mm: blk = int(mm.group(1))
            if 'Analytic rank' in x and blk is not None: analytic.add(blk)
        for x in joined:
            if re.match(r'^(?:[RPBSQMI]|MI|MS) \d+', x):
                if cur is not None: recs.append(cur)
                cur = x
            elif cur is not None and (x.startswith(' ') or x.startswith(']') or re.match(r'^[\d.\-\[ ,]', x)):
                cur += ' ' + x.strip()
            else:
                if cur is not None: recs.append(cur)
                cur = None
        if cur is not None: recs.append(cur)
        for x in recs:
            m = re.match(r'^([RPBSQMI]|MI|MS) (\d+) ?(.*)$', x)
            k, i, rest = m.group(1), int(m.group(2)), m.group(3)
            if k in ('MI', 'MS'): continue
            if i not in given: problems.append('%s: a result for id %d, which this request did not send' % (name, i)); continue
            if k == 'M' and i in analytic: rest += ' analytic'
            res.setdefault(i, []).append((k, rest.split(), name))
    problems += strict_problems(txt, C)
    # an M line counts only inside the block (MS i, or MI i k followed by 'I i k true') of its own curve
    ok_m = strict_m_ok(txt)
    for i in list(res):
        res[i] = [(k, v, r) for k, v, r in res[i] if k != 'M' or (i, r, '%d %s %s' % (i, v[0], v[1])) in ok_m]
    return res, problems

# ---- added in review (refx9k): tie each record to the program that printed it and to its own block ----
import hashlib
KNOWN = {  # sha256[:16] of a request's program (comment and call lines removed) -> record letters it may print
    '3f0e4c688b2e07c4': 'R', '1a0cea92f36ab62c': 'P', 'cc2d14d21ed27311': 'B', '699ac13daf32692e': 'BS',
    '7d3f51c982e22e9d': 'BS', 'b6c23864d6f98fdb': 'M', 'a7dfe3d075043960': 'MI', 'cad5e9cbd7992541': '',
    '3f27395b00bf7b35': '', 'facf423710c044a5': 'Q', 'ad84be098214ecb6': ''}
FMT = {'R': r'R \d+ \d+ \d+ [\d.]+', 'P': r'P \d+ -?\d+ \d+ [\d.]+',
       'B': r'B \d+ -?\d+ \[[\d, ]*\] [\d.E+-]+ [\d.]+', 'S': r'S \d+ \d+ \[[^\]]*\] [\d.]+',
       'M': r'M \d+ -?\d+ -?\d+ [\d.]+', 'I': r'I \d+ \d+ (true|false) [\d.]+', 'Q': r'Q .*'}
def _blocks(txt):
    for b in txt.split('\n=== '):
        if '--- input\n' not in b: continue
        inp = b.split('--- input\n', 1)[1].split('--- response\n', 1)[0]; out = b.split('--- response\n', 1)[1]
        name = (re.match(r'// (x9k_\d+)', inp) or [None, '?'])[1]
        body = '\n'.join(l for l in inp.splitlines() if not re.match(r'^(R|RI|RC|RT)\(', l) and not l.startswith('//') and l.strip())
        lines = [unxml(x) for x in re.findall(r'<line>(.*?)</line>', out, re.S)]
        j, cur = [], ''
        for x in lines:
            if x.endswith('\\'): cur += x[:-1]; continue
            j.append(cur + x); cur = ''
        if cur: j.append(cur)
        yield name, inp, body, '\n'.join(j)
def strict_problems(txt, C):
    pr = []
    for name, inp, body, out in _blocks(txt):
        if not re.search(r'^R\(|^RI\(', inp, re.M): continue          # requests whose results the table does not read
        h = hashlib.sha256(body.encode()).hexdigest()[:16]
        if h not in KNOWN: pr.append('%s: program text not one of the reviewed programs' % name); continue
        letters = KNOWN[h]
        recs = re.findall(r'(?m)^(?:[RPBSQMI]|MI|MS) \d+.*?(?=\n(?:[A-Z]{1,3} \d|\n|[A-Z][a-z])|\Z)', out, re.S)
        for r in recs:
            r1 = ' '.join(r.split())
            k = r1.split(' ', 1)[0]
            if k in ('MI', 'MS'): continue
            if k not in letters: pr.append('%s: record %r not printed by this program' % (name, r1[:30])); continue
            if not re.fullmatch(FMT[k], r1): pr.append('%s: incomplete or malformed record %r' % (name, r1[:40]))
        if 'S' in letters:
            mb = re.search(r'Saturation\(\[iso\(P\)\] cat \[mp\(g\) : g in Generators\(G\)\], (\d+)\)', inp)
            for m in re.finditer(r'(?m)^S \d+ (\d+) ', out):
                if not mb or m.group(1) != mb.group(1): pr.append('%s: printed saturation bound %s is not the bound in the program' % (name, m.group(1)))
    return pr
def strict_m_ok(txt):
    """(id, request, 'id lo hi') of every M line that lies in its own block; an MI block also needs its I line true"""
    ok = set()
    for name, inp, body, out in _blocks(txt):
        parts = re.split(r'(?m)^(MS \d+|MI \d+ \d+)$', out)
        for j in range(1, len(parts), 2):
            hdr = parts[j].split(); seg = parts[j + 1]; i = int(hdr[1])
            m = re.search(r'(?m)^M (\d+) (-?\d+) (-?\d+) [\d.]+$', seg)
            if not m or int(m.group(1)) != i: continue
            ups = re.findall(r'(-?\d+) <= Rank\(E\) <= (-?\d+)', seg)
            if not ups or ups[-1][1] != m.group(3): continue
            if hdr[0] == 'MI' and not re.search(r'(?m)^I %d %s true [\d.]+$' % (i, hdr[2]), seg): continue
            ok.add((i, name, '%s %s %s' % (m.group(1), m.group(2), m.group(3))))
    return ok

def check_routes(txt):
    """the Magma records of the case-split route curves (RC, RT: routes/route_curves.json; CT/CTR: routes/ct_curves_18713.json)"""
    rc = json.load(open(os.path.join(HERE, 'routes', 'route_curves.json')))
    ct = json.load(open(os.path.join(HERE, 'routes', 'ct_curves_18713.json')))
    out, bad = {}, []
    for b in txt.split('\n=== '):
        if '--- input\n' not in b: continue
        inp = b.split('--- input\n', 1)[1].split('--- response\n', 1)[0]; resp = b.split('--- response\n', 1)[1]
        for m in re.finditer(r'^R[CT]\((\d+),(.*)\);$', inp, re.M):
            if m.group(2).split(',') != rc[int(m.group(1))]['ainv']: bad.append('route curve %s: model differs' % m.group(1))
        for m in re.finditer(r'^E := EllipticCurve\(\[([-\d,/]+)\]\); printf "CT (\d+) ', inp, re.M):
            if m.group(1).split(',') != ct[int(m.group(2))]['ainv']: bad.append('CT curve %s: model differs' % m.group(2))
        lines = [unxml(x) for x in re.findall(r'<line>(.*?)</line>', resp, re.S)]
        for x in lines:
            m = re.match(r'^RC (\d+) (\d+) (\d+) (\d+) ', x)
            if m and (m.group(2) == m.group(3) or m.group(4) == '0'): out[('route', int(m.group(1)))] = 'rank 0'
            m = re.match(r'^RT (\d+) (\d+) ', x)
            if m and m.group(2) == '0': out[('route', int(m.group(1)))] = 'rank 0'
            m = re.match(r'^CTR (\d+) \[ 0, 0 \]', x)
            if m: out[('ct', int(m.group(1)))] = 'rank 0'
    L = ['case-split route curves: %d of %d rank 0 by Magma (routes/route_curves.json); (18713,3617) Cassels-Tate curves: %s rank 0 (routes/ct_curves_18713.json); model problems: %d'
         % (sum(1 for k in out if k[0] == 'route'), len(rc), sorted(k[1] for k in out if k[0] == 'ct'), len(bad))]
    return L + ['  PROBLEM ' + x for x in bad], bad

def verdict(c, rs):
    """the second program's verdict for one curve"""
    if c['claim'] == 'rank0':
        for k, v, req in rs:
            if k == 'R' and int(v[0]) == int(v[1]):
                return 'rank0', 'Magma: #TwoSelmerGroup = #E[2] = %s, rank 0 (%s)' % (v[1], req)
        for k, v, req in rs:
            if k == 'P' and int(v[0]) == 0:
                return 'rank0', 'Magma: TwoPowerIsogenyDescentRankBound = 0, rank 0 (%s)' % req
        iso_ok = all(v[1] == 'true' for k, v, req in rs if k == 'I')
        for k, v, req in rs:
            if k == 'M' and int(v[1]) == 0 and 'analytic' not in v and iso_ok:
                on = ' on an isogenous curve (IsIsogenous true)' if any(kk == 'I' for kk, _, _ in rs) else ''
                return 'rank0', 'Magma: MordellWeilShaInformation (2-descent and Cassels-Tate) rank 0%s (%s)' % (on, req)
        b = [int(v[0]) for k, v, req in rs if k == 'P']
        s = ['%s/%s' % (v[0], v[1]) for k, v, req in rs if k == 'R']
        return 'open', 'Magma: not confirmed (#Sel2/#E[2] %s, TPID %s)' % (','.join(s) or '-', ','.join(map(str, b)) or 'not run')
    # rank 1 with a generator
    bnd = [(int(v[0]), v, req) for k, v, req in rs if k == 'B']
    sat = [(v, req) for k, v, req in rs if k == 'S']
    if not bnd: return 'open', 'Magma: not run'
    hi = min(b[0] for b in bnd)
    iso_ok = all(v[1] == 'true' for k, v, req in rs if k == 'I')
    mw = [v for k, v, req in rs if k == 'M' and 'analytic' not in v]
    if mw and iso_ok and min(int(v[1]) for v in mw) == 1: hi = 1
    hG = float(bnd[0][1][-2])
    txt = 'Magma: TwoPowerIsogenyDescentRankBound %d' % min(b[0] for b in bnd)
    if hi == 1 and min(b[0] for b in bnd) > 1: txt += ', MordellWeilShaInformation (2-descent and Cassels-Tate) rank 1%s' % (' on an isogenous curve' if any(k == 'I' for k, _, _ in rs) else '')
    if not sat: return ('rank1' if hi == 1 else 'open'), txt + '; saturation not run'
    best = None
    for v, req in sat:
        B = int(v[0]); hs = [float(x) for x in re.findall(r'[\d.]+(?:E[-+]?\d+)?', ' '.join(v[1:-1]))]
        nz = [h for h in hs if h > 1e-9]
        same = len(nz) == 1 and abs(nz[0] - hG) < 1e-9 * max(1.0, hG)
        if same and (best is None or B > best[0]): best = (B, req)
        if not same: return 'open', txt + '; Saturation at primes <= %d CHANGES the point (heights %s, %s)' % (B, nz, req)
    if hi != 1: return 'open', txt + ' (> 1); saturated at primes <= %d' % best[0]
    return 'rank1', txt + '; the point saturated at every prime <= %d, same height %.6f (%s)' % (best[0], hG, best[1])

def main():
    C = {}
    for l in open(CURVES):
        c = json.loads(l); C[c['id']] = c
    res, problems = parse_transcript(open(RAW).read(), C)
    V = {i: (('retired', 'not used (inventory error, see README)') if C[i].get('retired') else verdict(C[i], res.get(i, []))) for i in C}
    # the rows
    rows = []
    for path, blk in ((F0, None), (G3, 'g3')):
        lines = open(path).read().splitlines()
        for l in lines[1:]:
            a = l.split('\t'); m, n = int(a[0]), int(a[1])
            block = blk or ('1000<m<=9000' if m <= 9000 else '9000<m<=11000')
            if blk: block = '11000<m<=14000 (degenerate types)'
            rows.append([m, n, a[2], block, a[3], a[4], a[5]])
    byrow = {}
    for c in C.values():
        for r in c['rows']: byrow.setdefault(tuple(r), []).append(c['id'])
    other = OTHER_CLOSURES
    tors_ok = set()
    if os.path.exists(TORS):
        for l in open(TORS):
            mt = re.match(r'curve (\d+) .*-> closes given rank 0$', l.strip())
            if mt: tors_ok.add(int(mt.group(1)))
    problems += row_problems(rows, C, byrow)
    out = []
    cnt = Counter()
    for m, n, typ, block, step, detail, label in rows:
        ids = sorted(byrow.get((m, n), []))
        if step == 'class':
            sp, rem = 'none (local computations; no rank, no PARI)', 'none beyond the programs (tier D)'
            kind = 'class'
        elif not ids:
            o = other.get('%d,%d' % (m, n))
            if o: sp, rem, kind = o['second'], o['remaining'], 'other'
            else: sp, rem, kind = 'none', 'OPEN' if 'OPEN' in label or step == 'open' else label, 'open'
        else:
            vs = [V[i] for i in ids]
            sp = '; '.join('curve %d %s' % (i, V[i][1]) for i in ids)
            conds = []
            for i in ids:
                c = C[i]; v = V[i][0]
                if c['claim'] == 'rank0':
                    if v != 'rank0': conds.append('rank 0 of curve %d rests on PARI%s' % (i, ' and a numerical L-value' if c['curve'].startswith('lv:') or c.get('pari_bound', 0) > 0 else ''))
                else:
                    if c.get('assume_rank1'): conds.append('rank 1 of curve %d ASSUMED (not proved by PARI, by the repository descent, or by Magma)' % i)
                    elif v != 'rank1': conds.append('rank 1 of curve %d rests on PARI' % i)
                    if 'repository route' in label:
                        conds.append('the generator of curve %d: saturated by the repository\'s Sage route (Cremona-Siksek height bound, route_wide.txt / route_twist.txt, tier C/D); Magma: no prime factor of the index <= %s' % (i, re.search(r'<= (\d+)', V[i][1]).group(1) if '<= ' in V[i][1] else '?'))
                    else:
                        conds.append('the generator of curve %d: index with no prime factor <= %s, larger primes not excluded (no height lower bound)' % (i, re.search(r'<= (\d+)', V[i][1]).group(1) if '<= ' in V[i][1] else '1000 (PARI)'))
                    if c['curve'].startswith('route'): conds.append('(b) the reading of the Checcoli-Veneziano-Viada constants')
            rem = '; '.join(conds) if conds else 'none (the closing step\'s programs, tier D)'
            kind = 'rank0' if all(C[i]['claim'] == 'rank0' for i in ids) else 'rank1'
            if (m, n) in ANY_OF:
                good = [i for i in ids if V[i][0] == 'rank0' and i in tors_ok]
                if good:
                    rem = ('none (the closing step\'s programs, tier D): one of the listed curves suffices; curve %d has rank 0 by '
                           "Magma's descent and its torsion gives only degenerate t (torsion_check.txt), so the numerical "
                           'L-value is not needed' % good[0])
        oc = other.get('%d,%d' % (m, n))
        if oc and kind == 'open': kind = 'other'
        cnt[(block, step, 'conditions removed' if rem.startswith('none') else 'open (closure elsewhere)' if kind == 'other' and step == 'open'
             else 'conditional' if kind not in ('open',) else 'open')] += 1
        out.append([m, n, typ, block, step, detail, label, ','.join(map(str, ids)) or '-', sp, rem, (oc['second'] + ' | remaining: ' + oc['remaining']) if oc else '-'])
    tsv = '# Written by an AI model (x9k, run 18), not read by a person. Generated by build_table.py; see README.md.\n'
    tsv += 'm\tn\ttype\tblock\tstep\tdetail\tlabel (as committed)\tclosing curves (curves.tsv ids)\tsecond program (run 18)\tconditions that remain\tanother closure (other experiments; run 18 routes)\n'
    tsv += ''.join('\t'.join(map(str, r)) + '\n' for r in out)
    ctsv = '# Written by an AI model (x9k, run 18), not read by a person. Generated by build_table.py; see README.md.\n'
    ctsv += 'id\tpair\tcurve\tclaim\trange\tainv\tpoint\tPARI claim\tsecond program verdict\trows\n'
    for i in sorted(C):
        c = C[i]
        ctsv += '%d\t%d,%d\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' % (i, c['pair'][0], c['pair'][1], c['curve'], c['claim'], c['range'],
                 ' '.join(map(str, c['ainv'])), ' '.join(c['gen']) if c.get('gen') else '-', c.get('src', ''), V[i][1],
                 ' '.join('%d,%d' % tuple(r) for r in c['rows']))
    S = ['Extended census table (experiment, not counted; written by an AI model (x9k), not read by a person)',
         'rows: %d; transcript problems: %d' % (len(out), len(problems))]
    for p in problems[:10]: S.append('  PROBLEM ' + p)
    blocks = OrderedDict()
    for k, v in sorted(cnt.items()): blocks.setdefault(k[0], []).append((k[1], k[2], v))
    for b, L in blocks.items():
        S.append(b + ': ' + str(sum(v for _, _, v in L)))
        for st, cond, v in L: S.append('  %-18s %-20s %d' % (st, cond, v))
    vc = Counter((c['range'], c['claim'], V[i][0]) for i, c in C.items())
    S.append('curves (range, claim, verdict):')
    for k, v in sorted(vc.items()): S.append('  %s %s %s: %d' % (k + (v,)))
    S.append('ratios with a condition left: ' + str(sum(1 for r in out if not r[9].startswith('none'))))
    RL, rbad = check_routes(open(RAW).read()); S += RL; problems += rbad
    summary = '\n'.join(S) + '\n'
    files = {'CENSUS_EXTENDED.tsv': tsv, 'curves.tsv': ctsv, 'census_extended.txt': summary,
             'lean_candidates.tsv': lean_candidates(out, V),
             'other_closures.json': json.dumps(OTHER_CLOSURES, indent=1) + '\n'}
    files.update(route_jsons())
    print(summary, end='')
    if problems: print('transcript problems: %d' % len(problems));
    if WRITE:
        for f, s in files.items(): open(os.path.join(HERE, f), 'w').write(s)
        return 1 if problems else 0
    bad = [f for f, s in files.items() if not os.path.exists(os.path.join(HERE, f)) or open(os.path.join(HERE, f)).read() != s]
    if bad or problems:
        for p in problems[:20]: print('PROBLEM', p)
        print('DIFFERS:', bad); return 1
    print('# matches ' + ', '.join(sorted(files)))
    return 0

def partner(m, n):
    a, b = m + n, abs(m - n)
    from math import gcd
    g = gcd(a, b); a, b = a // g, b // g
    return (max(a, b), min(a, b))

def row_problems(rows, C, byrow):
    """the row -> curve assignment of curves.jsonl against the committed tables (pure Python): every degenerate row closed
    by a curve step has a curve; every curve of a row belongs to the row or its partner; a second-descent row 'closed by
    KEY' / 'class KEY' uses a curve of that KEY at the pair named; a Demjanenko-Manin row uses the curve and pair named"""
    pr = []
    for m, n, typ, block, step, detail, label in rows:
        ids = byrow.get((m, n), [])
        if step in ('second descent', 'rank 0', 'L-value', 'Demjanenko-Manin', 'repository route') and not ids:
            pr.append('row (%d,%d): step %s but no curve in curves.jsonl' % (m, n, step))
        for i in ids:
            p = tuple(C[i]['pair'])
            if p not in ((m, n), partner(m, n)):
                pr.append('row (%d,%d): curve %d belongs to %s, neither the row nor its partner' % (m, n, i, p))
        if '1000 < m <= 11000 table' in detail: continue
        mt = re.match(r'^(?:partner \((\d+), ?(\d+)\):? )?(?:closed by|class) (\S+)$', detail)
        if step == 'second descent' and mt:
            at = (int(mt.group(1)), int(mt.group(2))) if mt.group(1) else (m, n)
            if not any(C[i]['curve'].startswith('sd:%s:' % mt.group(3)) and tuple(C[i]['pair']) == at for i in ids):
                pr.append('row (%d,%d): no curve of class %s at %s' % (m, n, mt.group(3), at))
        mt = re.match(r'^(\S+) of \((\d+), (\d+)\)$', detail) or re.match(r'^(?:partner \((\d+), (\d+)\): )?curve (\S+)$', detail)
        if step == 'Demjanenko-Manin' and mt:
            if detail.startswith('curve') or detail.startswith('partner'):
                name = mt.group(3); at = (int(mt.group(1)), int(mt.group(2))) if mt.group(1) else (m, n)
            else:
                name = mt.group(1); at = (int(mt.group(2)), int(mt.group(3)))
            if not any(C[i]['curve'] == 'dm:' + name.replace('-partner', '') and tuple(C[i]['pair']) == at for i in ids):
                pr.append('row (%d,%d): no Demjanenko-Manin curve %s at %s' % (m, n, name, at))
    return pr

def lean_candidates(out, V):
    L = ['# Written by an AI model (x9k, run 18), not read by a person. Generated by build_table.py. Closures of the extended census',
         '# whose every rank input is a plain 2-descent on a curve with full rational 2-torsion (#TwoSelmerGroup = #E[2] = 4 in Magma;',
         '# the shape of lean_rank RankZeroGen): candidates for a Lean route (the second-descent rows: the run-17 route, with the',
         '# five-class step, CensusLocalStep5; the rank-0-quotient rows: global.py\'s route). A candidate list only: the class step,',
         '# the curve construction and step 8 (resp. the torsion step) would each need their Lean certificate; nothing here is in Lean.',
         'm\tn\tblock\tstep\tcurve ids']
    for r in out:
        ids = [int(x) for x in r[7].split(',')] if r[7] != '-' else []
        if not ids or r[4] not in ('second descent', 'rank 0', 'L-value'): continue
        if all('TwoSelmerGroup = #E[2] = 4' in V[i][1] for i in ids):
            L.append('\t'.join(map(str, [r[0], r[1], r[3], r[4], r[7]])))
    return '\n'.join(L) + '\n'

def route_jsons():
    """routes/route_curves.json and routes/ct_curves_18713.json, rebuilt from the committed runs close_open.jsonl, close_ct.jsonl"""
    from fractions import Fraction as Fr
    rc = []
    for l in open(os.path.join(HERE, 'routes', 'close_open.jsonl')):
        r = json.loads(l)
        if not r['closed']: continue
        for case, fs in r['cases'].items():
            for f in fs:
                if f['step8'] != 'closed': continue
                for a in f['curves']:
                    rc.append(dict(pair=r['pair'], case=case, quartic=f['quartic'], d=f['d'], twist=f['twist'], ainv=[str(Fr(x)) for x in a]))
    ct = []
    for l in open(os.path.join(HERE, 'routes', 'close_ct.jsonl')):
        r = json.loads(l)
        if r['pair'] != [18713, 3617]: continue
        for case, fs in r['cases'].items():
            for f in fs:
                for a, p in zip(f['curves'], f['pari']):
                    ct.append(dict(case=case, quartic=f['quartic'], d=f['d'], twist=f['twist'], ainv=[str(x) for x in a], pari=p))
    return {os.path.join('routes', 'route_curves.json'): json.dumps(rc, indent=0),
            os.path.join('routes', 'ct_curves_18713.json'): json.dumps(ct, indent=0)}

def negative():
    """forged inputs: the four in-process cases of run 18, then the fourteen of review refx9k (its forge.py, forge2.py),
    each on a scratch copy of this folder, checked by running this script on the copy"""
    import tempfile, shutil, subprocess
    C = {}
    for l in open(CURVES):
        c = json.loads(l); C[c['id']] = c
    txt = open(RAW).read()
    res, problems = parse_transcript(txt, C)
    assert not problems, problems[:3]
    out = []
    i0 = next(i for i in sorted(C) if verdict(C[i], res.get(i, []))[0] == 'rank0' and C[i]['claim'] == 'rank0')
    C2 = json.loads(json.dumps(C)); C2 = {int(k): v for k, v in C2.items()}; C2[i0]['ainv'][3] += 1
    _, pr = parse_transcript(txt, C2); out.append(('model of curve %d changed (in process)' % i0, bool(pr)))
    t2 = re.sub(r'<line>R %d [^<]*</line>' % i0, '', txt); t2 = re.sub(r'<line>P %d [^<]*</line>' % i0, '', t2)
    r2, _ = parse_transcript(t2, C); out.append(('results of curve %d removed (in process)' % i0, verdict(C[i0], r2.get(i0, []))[0] != 'rank0'))
    m = re.search(r'<line>R (\d+) (\d+) \2 ', txt)
    j = int(m.group(1)); t3 = txt.replace(m.group(0), '<line>R %d %d %s ' % (j, 2 * int(m.group(2)), m.group(2)), 1)
    r3, _ = parse_transcript(t3, C)
    out.append(('#Sel2 of curve %d doubled (in process)' % j, verdict(C[j], [x for x in r3.get(j, []) if x[0] == 'R'])[0] != 'rank0'))
    t4 = txt.replace('<line>R %d ' % i0, '<line>R %d ' % (max(C) + 5), 1)
    _, pr4 = parse_transcript(t4, {**C, max(C) + 5: C[i0]})
    out.append(('a result moved to an id that was not sent (in process)', bool(pr4)))
    env = dict(os.environ, MSS_REPO=ROOT)
    def run(d, *a):
        return subprocess.run([sys.executable, '-I', '-B', os.path.join(d, 'build_table.py')] + list(a), cwd=d, env=env, capture_output=True, text=True)
    def sub1(p, old, new):
        t = open(p).read(); assert old in t, old[:60]; open(p, 'w').write(t.replace(old, new, 1))
    def cur45(d):
        for l in open(os.path.join(d, 'curves.tsv')):
            if l.startswith('45\t'): return l.split('\t')[8]
    R = 'magma_x9k_raw.txt'
    def f2(d):
        t = open(os.path.join(d, R)).read()
        mm = re.search(r'^RI\(45,3,[^\n]*\[([-\d/]+),([-\d/]+)\]\);$', t, re.M)
        open(os.path.join(d, R), 'w').write(t.replace(mm.group(0), mm.group(0).replace(mm.group(1), '1', 1), 1))
    def f5(d):
        t = open(os.path.join(d, R)).read(); mm = re.search(r'<line>P 6 0 4 [\d.]+</line>', t)
        open(os.path.join(d, R), 'w').write(t.replace(mm.group(0), '<line>P 6 0</line>', 1))
    def f7(d):
        t = open(os.path.join(d, R)).read(); a = t.index('<line>MI 45 3</line>'); b = t.index('<line>M 45 0 0 0.430</line>')
        open(os.path.join(d, R), 'w').write(t[:a] + t[a:b].replace('    0 &lt;= Rank(E) &lt;= 0', '    0 &lt;= Rank(E) &lt;= 2') + t[b:])
    def f8(d):
        L = open(os.path.join(d, 'curves.jsonl')).read().splitlines()
        c = json.loads(L[0]); c['rows'] = [[1201, 179]]; L[0] = json.dumps(c)
        open(os.path.join(d, 'curves.jsonl'), 'w').write('\n'.join(L) + '\n')
    FALSE = '#TwoSelmerGroup = #E[2] (plain 2-descent)'
    def f10(d):     # the JSON alone falsified (build_table.py holds the text)
        p = os.path.join(d, 'other_closures.json'); o = json.load(open(p))
        o['11165,7548']['second'] = o['11165,7548']['second'].replace('MordellWeilShaInformation, 2-descent and Cassels-Tate', FALSE)
        json.dump(o, open(p, 'w'), indent=1)
    cases = [
        ('F1  I record of id 45 removed', lambda d: sub1(os.path.join(d, R), '<line>I 45 3 true 0.010</line>', ''), 'check'),
        ('F1b I record of id 45 removed, outputs rewritten (--write)', lambda d: sub1(os.path.join(d, R), '<line>I 45 3 true 0.010</line>', ''), 'write45'),
        ('F2  the isogenous model sent for id 45 changed', f2, 'check'),
        ('F3  program text changed (x9k_3 prints #E[2] twice)', lambda d: sub1(os.path.join(d, R), 'printf "R %o %o %o %o\\n", i, s, n2, Cputime(t);', 'printf "R %o %o %o %o\\n", i, n2, n2, Cputime(t);'), 'check'),
        ('F4  saturation bound 200 in the program, 2000 printed', lambda d: sub1(os.path.join(d, R), 'cat [mp(g) : g in Generators(G)], 2000);', 'cat [mp(g) : g in Generators(G)], 200);'), 'check'),
        ('F5  a truncated TPID record (P 6 0)', f5, 'check'),
        ('F6  M/I records of id 45 moved into the block of id 60', lambda d: sub1(os.path.join(d, R), '<line>M 45 0 0 0.430</line><line>I 45 3 true 0.010</line><line>MI 60 5</line>', '<line>MI 60 5</line><line>M 45 0 0 0.430</line><line>I 45 3 true 0.010</line>'), 'check'),
        ('F7  verbose bound of id 45 says <= 2, M line says 0', f7, 'check'),
        ('F8  curves.jsonl: curve 0 assigned to another row', f8, 'check'),
        ('F9  F8, outputs rewritten (--write)', f8, 'write'),
        ('F10 other_closures.json text falsified', f10, 'check'),
        ('F10b F10, outputs rewritten (--write)', f10, 'writefalse'),
        ('F11 route record RT 7: bound 1', lambda d: sub1(os.path.join(d, R), '<line>RT 7 0 4 0.110</line>', '<line>RT 7 1 4 0.110</line>'), 'check'),
        ('F12 I record with another k than its MI block', lambda d: sub1(os.path.join(d, R), '<line>I 45 3 true 0.010</line>', '<line>I 45 4 true 0.010</line>'), 'check'),
        ('F13 CTR 0 of (18713,3617) changed to [0, 2]', lambda d: sub1(os.path.join(d, R), '<line>CTR 0 [ 0, 0 ] 0.520</line>', '<line>CTR 0 [ 0, 2 ] 0.520</line>'), 'check'),
    ]
    tmp = tempfile.mkdtemp(prefix='x9k_neg_')
    try:
        for name, mut, mode in cases:
            d = os.path.join(tmp, 'case'); shutil.rmtree(d, ignore_errors=True)
            shutil.copytree(HERE, d, ignore=shutil.ignore_patterns('__pycache__'))
            mut(d)
            if mode == 'check':
                ok = run(d).returncode != 0; how = 'refused by the check'
            elif mode == 'write45':
                w = run(d, '--write'); ok = w.returncode != 0 or 'rank 0' not in (cur45(d) or ''); how = 'no rank-0 claim for curve 45 after --write'
            elif mode == 'write':
                w = run(d, '--write'); ok = w.returncode != 0 or run(d).returncode != 0; how = 'refused (row check)'
            else:
                w = run(d, '--write')
                ok = FALSE not in open(os.path.join(d, 'other_closures.json')).read() and FALSE not in open(os.path.join(d, 'CENSUS_EXTENDED.tsv')).read()
                how = 'the falsified text is not in the outputs after --write'
            out.append((name, ok if ok else False))
            if ok: out[-1] = (name + ' [' + how + ']', True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    for what, ok in out: print('%-100s %s' % (what, 'caught' if ok else 'NOT CAUGHT'))
    print('# %d of %d caught' % (sum(1 for _, ok in out if ok), len(out)))
    return 0 if all(ok for _, ok in out) else 1

if __name__ == '__main__':
    sys.exit(negative() if '--negative' in sys.argv else main())
