# Written by an AI model (h1), not read by a person.
"""H1 item 4, part B at many slopes: the full plain-Python recomputation (simple_check.py's functions: tensors ->
rows -> minors -> exact local supports -> Newton chains -> bounds) on the lines L_c: y = c (x - 2) + 5 of G1E's pencil,
one JSON per slope in B_slopes/ (restartable).  For every slope and every one of the 13 special points: contents,
chains of the three minors at every centre, the bounds; compared with the c* = -2 reference (containment, equality)
and with G1E's stored gen_spec data where G1E has the point.
Usage: python3 -I run_slopes.py sample|all
"""
import json
import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import simple_check as S  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'B_slopes')
os.makedirs(OUT, exist_ok=True)
REF = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'B_ref_c-2.json')))['data']


def g1e_data(c):
    fn = os.path.join(S.GEN_SPEC, 'spec_c%d.json' % c)
    return json.load(open(fn))['data'] if os.path.exists(fn) else {}


def slopes_g1e():
    return sorted(int(fn[6:-5]) for fn in os.listdir(S.GEN_SPEC) if fn.startswith('spec_c') and fn.endswith('.json'))


def compare(c, data):
    g = g1e_data(c)
    inside_all, equal_ref, equal_g1e, n_g1e = True, True, True, 0
    for nm, d in data.items():
        r = REF[nm]
        for j in range(3):
            for ci in range(len(d['chains'][j])):
                ch = [tuple(v) for v in d['chains'][j][ci]]
                rch = [tuple(v) for v in r['chains'][j][ci]]
                inside_all &= S.inside(ch, d['content'][j], rch, r['content'][j])
                equal_ref &= (ch == rch and d['content'][j] == r['content'][j])
        if nm in g:
            n_g1e += 1
            gd = g[nm]
            same = gd['content'] == d['content']
            for ci, cen in enumerate(gd['centres']):
                for j in range(3):
                    same &= [tuple(v) for v in cen['minors'][j]['chain']] == [tuple(v) for v in d['chains'][j][ci]]
            equal_g1e &= same
    return inside_all, equal_ref, equal_g1e, n_g1e


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'sample'
    allc = slopes_g1e()
    rnd = random.Random(31337)
    extremes = sorted(allc, key=abs)[-8:]
    sample = []
    for c in [-2] + extremes + rnd.sample(allc, 60):
        if c not in sample:
            sample.append(c)
    order = sample if mode == 'sample' else sample + [c for c in allc if c not in sample]
    names, tens = S.load_tensors()
    Cs = S.make_Cs()
    for c in order:
        fn = os.path.join(OUT, 'B_c%d.json' % c)
        if os.path.exists(fn):
            continue
        t0 = time.time()
        c1, c0 = c, 5 - 2 * c
        rows = S.rows_on_line(tens, c1, c0)
        Ms = S.minors(rows, Cs)
        data = S.local_data_line(Ms, c1, c0)
        total = sum(min(d['lambda']) for d in data.values())
        ins, eqr, eqg, ng = compare(c, data)
        out = {'note': 'Written by an AI model (h1), not read by a person.', 'slope': c, 'line': [c1, c0],
               'data': data, 'total': total, 'inside_ref': ins, 'equal_ref': eqr, 'equal_g1e': eqg,
               'points_in_g1e': ng, 'secs': round(time.time() - t0, 1)}
        json.dump(out, open(fn + '.tmp', 'w'))
        os.replace(fn + '.tmp', fn)
        print('c = %5d  total %d  inside %s  equal to ref %s  equal to G1E (%d points) %s  %.0f s' % (
            c, total, ins, eqr, ng, eqg, time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
