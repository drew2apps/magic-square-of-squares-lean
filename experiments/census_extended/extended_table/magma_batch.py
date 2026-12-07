#!/usr/bin/env python3
"""Written by an AI model (x9k, run 18), not read by a person.
Write one Magma calculator request (x9k_<N>.m) for a list of inventory ids (curves.jsonl), and record it in
requests.json.  Kinds:
  sel   : for each curve, #TwoTorsionSubgroup(E) and #TwoSelmerGroup(E)  (rank <= log2(#Sel2) - log2(#E[2]))
  tpid  : TwoPowerIsogenyDescentRankBound on the minimal model, T a point of order 2
  sat   : rank-1 curves: TwoPowerIsogenyDescentRankBound, the height of the given point G, Saturation([G] cat torsion, 2000)
          (p-saturation for every prime p <= 2000; x9k_63 used 20000), heights after saturation
  mwsi  : MordellWeilShaInformation (2-descent and Cassels-Tate), verbose
(The RI requests (MordellWeilShaInformation on an isogenous member), the route requests and the probes x9k_1, 2, 53-55,
61, 62 were written by one-off commands; their text is in magma_x9k_raw.txt and their ids in requests.json.)
usage: magma_batch.py N kind id,id,... | magma_batch.py N kind --from FILE"""
import sys, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.environ.get('MSS_WORKSPACE', '<workspace>'), 'x9k')   # the session's output folder (0.9.0: MSS_WORKSPACE, see history/MOVED_IN_0.9.0.md)
C = {}
for l in open(os.path.join(HERE, 'curves.jsonl')):
    c = json.loads(l); C[c['id']] = c

HEAD = '// x9k_%d (%s): written by an AI model (x9k), not read by a person. Curves from x9k/curves.jsonl (ids below).\n'
PROC = {
 'sel': '''procedure R(i, a2, a4, a6)
 E := EllipticCurve([0, a2, 0, a4, a6]); t := Cputime();
 n2 := #TwoTorsionSubgroup(E); s := #TwoSelmerGroup(E);
 printf "R %o %o %o %o\\n", i, s, n2, Cputime(t);
end procedure;
''',
 'tpid': '''procedure R(i, a2, a4, a6)
 E := EllipticCurve([0, a2, 0, a4, a6]); t := Cputime();
 M, iso := MinimalModel(E); G, mp := TorsionSubgroup(M); T := mp((Order(G.1) div 2)*G.1);
 hi := TwoPowerIsogenyDescentRankBound(M, T);
 printf "P %o %o %o %o\\n", i, hi, #TwoTorsionSubgroup(E), Cputime(t);
end procedure;
''',
 'iso': '''procedure R(i, a2, a4, a6)
 E := EllipticCurve([0, a2, 0, a4, a6]); t := Cputime();
 I := IsogenousCurves(E);
 printf "Q %o %o %o %o\\n", i, #I, [ <#TwoSelmerGroup(F), #TwoTorsionSubgroup(F)> : F in I ], Cputime(t);
end procedure;
''',
 'mwsi': '''SetVerbose("MWSha", 1);
procedure R(i, a2, a4, a6)
 E := EllipticCurve([0, a2, 0, a4, a6]); printf "MS %o\\n", i; t := Cputime();
 x := MordellWeilShaInformation(E : RankOnly := true);
 printf "M %o %o %o %o\\n", i, x[1], x[2], Cputime(t);
end procedure;
''',
 'sat': '''
procedure R(i, a2, a4, a6, x, y)
 E := EllipticCurve([0, a2, 0, a4, a6]); P := E![x, y]; t := Cputime();
 M, iso := MinimalModel(E); G, mp := TorsionSubgroup(M); T := mp((Order(G.1) div 2)*G.1);
 hi := TwoPowerIsogenyDescentRankBound(M, T);
 printf "B %o %o %o %o %o\\n", i, hi, [Order(mp(g)) : g in Generators(G)], Height(P), Cputime(t);
 t := Cputime(); S := Saturation([iso(P)] cat [mp(g) : g in Generators(G)], 2000);
 printf "S %o %o %o %o\\n", i, 2000, [Height(Q) : Q in S], Cputime(t);
end procedure;
''',
}

def line(kind, c):
    a = c['ainv']
    if kind in ('sel', 'tpid', 'iso', 'mwsi'):
        return 'R(%d,%d,%d,%d);\n' % (c['id'], a[1], a[3], a[4])
    x, y = c['gen']
    return 'R(%d,%d,%d,%d,%s,%s);\n' % (c['id'], a[1], a[3], a[4], x, y)

def main():
    N = int(sys.argv[1]); kind = sys.argv[2]
    ids = [int(x) for x in (open(sys.argv[4]).read().split() if sys.argv[3] == '--from' else sys.argv[3].split(','))]
    s = HEAD % (N, kind) + PROC[kind] + ''.join(line(kind, C[i]) for i in ids)
    assert len(s) < 50000, len(s)
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, 'x9k_%d.m' % N), 'w').write(s)
    rq = os.path.join(HERE, 'requests.json')
    R = json.load(open(rq)) if os.path.exists(rq) else {}
    R[str(N)] = dict(kind=kind, ids=ids)
    json.dump(R, open(rq, 'w'), indent=0)
    print(N, kind, len(ids), len(s))

if __name__ == '__main__':
    main()
