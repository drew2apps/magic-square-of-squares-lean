# Written with Claude (an AI model). push4_allclass: label every output file of this folder (logs, jsonl, json)
# with "Written with Claude (an AI model)" if it does not already carry the label. Tier D.
import os, json
D = './'
LAB = 'Written with Claude (an AI model). push4_allclass output (Tier D: machine output, not read by a person).'
for fn in sorted(os.listdir(D)):
    p = D + fn
    if not os.path.isfile(p) or fn.endswith(('.py', '.gp', '.md')): continue
    txt = open(p).read()
    if 'Written with Claude' in txt[:400]: continue
    if fn.endswith('.json'):
        obj = json.loads(txt)
        json.dump({'note': LAB, 'data': obj}, open(p, 'w'), indent=0, default=list)
    elif fn.endswith('.jsonl'):
        open(p, 'w').write(json.dumps({'note': LAB}) + '\n' + txt)
    else:
        open(p, 'w').write('# ' + LAB + '\n' + txt)
    print('labelled', fn)
