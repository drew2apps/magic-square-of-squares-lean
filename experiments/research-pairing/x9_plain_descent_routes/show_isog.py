import json,sys
for l in sys.stdin:
    try: r=json.loads(l)
    except Exception: print(l.strip()[:300]); continue
    print(r['curve'],(r['a'],r['b']),'bound',r['bound'],'#Sel_phi',len(r['sel_phi']),'#Sel_phihat',len(r['sel_phihat']),'undec',r['undecided_branches'])
