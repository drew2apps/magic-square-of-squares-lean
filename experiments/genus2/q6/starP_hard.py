"""Written by an AI model (g2), not read by a person.
Re-run single starP.py cases that timed out, with the refined odd-root split: for every odd root of F other than
(1:0), which of the two extra square roots vanishes there (to order >= (e+1)/2, i.e. G vanishes to order >= e + 1)
and that the other does not (Rabinowitsch).  The union over the 2^(#odd roots - 1) choices is the original case.
usage: starP_hard.py 'K0' p 'm' 'S1' 'S2' 'k1,k2' [seconds]"""
import sys, time, itertools
args = list(sys.argv)
sys.argv = [args[0], args[1], args[2]]
src = open('starP.py').read().split("if __name__ == '__main__':")[0]
exec(src)
m = tuple(int(x) for x in args[3].split(',')); tr = (tuple(int(x) for x in args[4].split(',')), tuple(int(x) for x in args[5].split(',')))
ks = tuple(int(x) for x in args[6].split(',')); tl = int(args[7]) if len(args) > 7 else 3600
oddl = [lbl for lbl in range(1, len(m)) if m[lbl] % 2]
print('K0', K0, 'p', P0, 'pattern', m, 'pair', tr, 'case', ks, 'odd labels besides 0:', oddl); sys.stdout.flush()
allunit = True
for sp in itertools.product((0, 1), repeat=len(oddl)):
    SPLIT = sp
    t0 = time.time(); st, line = run_one(m, tr, tl, ks)
    print('  split %s: %s %s (%.0f s)' % (sp, st, line, time.time() - t0)); sys.stdout.flush()
    allunit = allunit and st == 'unit'
print('RESULT: all splits unit:', allunit)
