# Written with Claude (an AI model). push4_allclass: the DM box on the REMAINING rank-[1,1] classes with a generator
# among all 2,331 classes of push3_cong's survivors (not only both-odd ones), and counts over ALL survivor lines
# (both-odd and not). Output box_other.jsonl, run_all.log. Tier D.
import json, sys, collections, time
sys.path.insert(0, '.')
import box_known as bk
D = './'; ROOT = '../../'
dc = json.load(open(ROOT + 'search/census/dangerous_cong.json'))
done = set()
for fn in ['box_known.jsonl', 'gen_hunt_box.jsonl']:
    for l in open(D + fn):
        o = json.loads(l)
        if 'tau' in o: done.add((tuple(o['tau']), o['d']))
gen = {}
for line in open(ROOT + 'search/census/mw_results.jsonl'):
    j = json.loads(line)
    if j.get('rank') == [1, 1] and j.get('ngens', 0) >= 1 and j.get('gens'): gen.setdefault((tuple(j['tau']), j['g']), j)
allcls = set((tuple(c['fibre']), c['g']) for c in dc['classes'])
todo = sorted(k for k in allcls if k in gen and k not in done)
print('all survivor classes', len(allcls), ' rank-1 with generator not yet boxed:', len(todo), flush=True)
out = open(D + 'box_other.jsonl', 'w'); out.write(json.dumps({'note': 'Written with Claude (an AI model). push4_allclass box_other output.'}) + '\n')
for (tau, g) in todo:
    j = gen[(tau, g)]
    try:
        g0 = str(bk.pari(j['gens'])[0]).replace(' ', '')
        res = bk.run_class(tau[0], tau[1], g, j['n0'], g0, j.get('halves', 0))
    except Exception as e:
        res = {'tau': list(tau), 'd': g, 'error': repr(e)[:200]}
    out.write(json.dumps(res) + '\n')
out.close()
closed = set()
for fn in ['box_known.jsonl', 'gen_hunt_box.jsonl', 'box_other.jsonl']:
    for l in open(D + fn):
        o = json.loads(l)
        if 'circle_hits' in o and not [h for h in o['circle_hits'] if not h.get('degenerate')]: closed.add((tuple(o['tau']), o['d']))
nd = 0
for l in open(D + 'box_other.jsonl'):
    o = json.loads(l)
    if 'circle_hits' in o and [h for h in o['circle_hits'] if not h.get('degenerate')]: nd += 1
print('closed classes (all):', len(closed), ' new classes with a NON-degenerate circle point:', nd)
cnt = collections.Counter()
for line in open(ROOT + 'degenerate_dm/heights/survivors_after_cong.txt'):
    if line.startswith('#'): continue
    f = line.split()
    if len(f) < 15: continue
    tau = (int(f[1]), int(f[2])); sig = (int(f[3]), int(f[4])); g, g2 = int(f[5]), int(f[6]); bo = f[-2]
    a = (tau, g) in closed; b = (sig, g2) in closed
    cnt[('both_odd' if bo == '1' else 'not both_odd', 'closed side' if (a or b) else 'open')] += 1
for k, v in sorted(cnt.items()): print(k, v)
tot = sum(cnt.values()); rem = sum(v for k, v in cnt.items() if k[1] == 'closed side')
print('all survivor lines', tot, ' with a side closed modulo C0*:', rem, f'({100*rem/tot:.1f}%)')
