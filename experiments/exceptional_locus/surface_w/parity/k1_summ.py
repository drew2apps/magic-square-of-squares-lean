# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# Summary of k1_quad.jsonl (and wildA's sel_r40.jsonl): per fibre, is some odd twist of the R6 quadruple at rank mu - 1?
# Written with Claude (an AI model), agent RANKSTONES. Tier D.
import json, sys, collections
for fn in sys.argv[1:]:
    rows = [json.loads(l) for l in open(fn)]; ok = [d for d in rows if d['st'] == 'ok']
    cat = collections.Counter(); blocked = []; exc = collections.Counter(); minsel = 0
    for d in ok:
        o = d['o']; odd = [k for k, v in o.items() if v['w'] == -1]
        cert = [k for k in odd if o[k]['hi'] <= o[k]['mu'] - 1]
        over = [k for k in odd if o[k]['lo'] >= o[k]['mu'] + 1]
        if any(o[k]['s2'] == o[k]['mu'] - 1 for k in odd): minsel += 1
        for k in odd:
            if o[k]['lo'] == o[k]['hi']: exc[o[k]['lo'] - (o[k]['mu'] - 1)] += 1
        if cert: cat['certified'] += 1
        elif len(over) == len(odd): cat['blocked'] += 1; blocked.append((d['r'], d['s']))
        else: cat['undecided'] += 1
    print(fn.split('/')[-1], 'fibres', len(rows), 'ok', len(ok), dict(cat), '| min 2-Selmer odd twist on', minsel,
          '| odd twists with proved rank: excess rank - (mu-1) counts', dict(sorted(exc.items())), '| blocked:', blocked)
