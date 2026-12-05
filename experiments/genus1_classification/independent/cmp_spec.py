"""Written by an AI model (REV25-A), not read by a person.
Compare REV25-A's local data (out_c<c>.json of rv_lower.py) with G1E's stored gen_spec/spec_c<c>.json:
contents of the three minors and the Newton chain of each minor at each centre, at every point G1E stored."""
import json, sys
mine = json.load(open(sys.argv[1]))['points']
g = json.load(open(sys.argv[2]))['data']
nd = 0; npts = 0
for name, gv in g.items():
    mv = mine[name]
    npts += 1
    if gv['content'] != mv['content']:
        print('CONTENT DIFF', name, gv['content'], mv['content']); nd += 1
    if len(gv['centres']) != len(mv['centres']):
        print('NCENTRE DIFF', name); nd += 1; continue
    for k, (gc, mc) in enumerate(zip(gv['centres'], mv['centres'])):
        for j in range(3):
            gch = [tuple(v) for v in gc['minors'][j]['chain']]
            mch = [tuple(v) for v in mc['chains'][j]]
            if gch != mch or gc['minors'][j]['e'] != mc['e'][j]:
                print('CHAIN DIFF', name, k, j, gch, mch); nd += 1
print('points compared:', npts, ' differences:', nd)
