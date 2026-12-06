#!/bin/bash
# I4 round 12b: resume chunk 18000 on one spare core (round 12 D). The pairs of chunk_18000.json[k::2] not yet in
# sd_18000_k.jsonl are run by the same wide_pari.py and appended to sd_18000_k.jsonl; then done_18000 and pipe_g3.py.
# Written by an AI model; not read by a person.
cd "$(dirname "$0")"
export MSS_REPO=${MSS_REPO:-../../../..}
s=$(date +%s)
for k in 0 1; do
  python3 -c "
import json
P = json.load(open('chunk_18000.json'))[$k::2]
done = {tuple(json.loads(l)['pair']) for l in open('sd_18000_$k.jsonl') if l.startswith('{')}
json.dump([p for p in P if tuple(p) not in done], open('chunk_18000_rest$k.json', 'w'))"
  nice -n 10 python3 ../census-wide/wide_pari.py chunk_18000_rest$k.json 0 1 >> sd_18000_$k.jsonl 2>> sd_18000_$k.err
done
echo "chunk 18000-19000 (resumed on one core, round 12b): $(( $(date +%s)-s )) s" >> times.txt; touch done_18000
s=$(date +%s); nice -n 10 python3 pipe_g3.py 18000 >> stages.log 2>&1; echo "stages 18000: exit $? $(( $(date +%s)-s )) s" >> times.txt
