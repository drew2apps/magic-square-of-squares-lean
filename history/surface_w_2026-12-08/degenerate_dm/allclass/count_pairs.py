# Written with Claude (an AI model). push4_allclass step 4: how many both-odd survivor pairs of push3_cong are
# removed by the all-class DM box (conditional on C0*), using box_known.jsonl (step 3b) and gen_hunt results.
# Tier D. Input: next/push3/search/dangerous_cong.json (both_odd_pairs: 221,859 lines, both orientations).
import json, collections, sys
ROOT = '../../'
dc = json.load(open(ROOT + 'search/census/dangerous_cong.json'))
closed = {}      # (tau, g) -> how
for fn in ['box_known.jsonl', 'gen_hunt_box.jsonl']:
    try:
        for line in open('./' + fn):
            j = json.loads(line)
            if 'circle_hits' not in j: continue
            nondeg = [h for h in j['circle_hits'] if not h.get('degenerate')]
            if not nondeg:
                closed[(tuple(j['tau']), j['d'])] = (fn, j['bounds'].get('brief_est'), j['hhat_min'])
    except FileNotFoundError:
        pass
print('classes closed modulo C0*:', len(closed))
cnt = collections.Counter(); upairs = collections.Counter(); seen = set()
open_stat = collections.Counter()
for p in dc['both_odd_pairs']:
    a = (tuple(p['tau']), p['g']) in closed; b = (tuple(p['sigma']), p['g2']) in closed
    k = 'both sides closed' if a and b else ('one side closed' if a or b else 'no side closed')
    cnt[k] += 1
    key = frozenset([(tuple(p['tau']), p['g']), (tuple(p['sigma']), p['g2'])])
    if (tuple(p['tau']), tuple(p['sigma'])) not in seen and (tuple(p['sigma']), tuple(p['tau'])) not in seen:
        seen.add((tuple(p['tau']), tuple(p['sigma']))); upairs[k] += 1
    if not (a or b):
        open_stat[tuple(sorted([p['status_tau'], p['status_sigma']]))] += 1
print('pair lines (both orientations):', sum(cnt.values()), dict(cnt))
print('unordered pairs:', sum(upairs.values()), dict(upairs))
print('removed (>= 1 side closed), lines:', cnt['one side closed'] + cnt['both sides closed'],
      f"= {100*(cnt['one side closed'] + cnt['both sides closed'])/sum(cnt.values()):.1f}%")
print('status of the remaining lines:')
for k, v in open_stat.most_common(): print('  ', k, v)
