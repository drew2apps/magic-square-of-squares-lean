"""L6 (round 18): control for the 2/5 rule in the wheel. Written by an AI model; not read by a person. Experiment
(tier D), not counted.
Compares two l6_sieve outputs over the same range and table: A without the rule (RULE = 0) and B with it (RULE = 1).
Checks that the survivors of A with 4 | m and 25 | m^2 + n^2 are exactly the survivors of B, and that every survivor of
B satisfies the rule. Exits 1 on a difference. Exact integer arithmetic.
usage (repository root): python3 -I -B experiments/local_laws_and_pairings/tau_els_sieve/l6_rule_control.py A_NO_RULE B_RULE"""
import sys


def rd(f, rule):
    out = set()
    for line in open(f):
        if line.startswith('S '):
            m, n = map(int, line.split()[1:3])
            if not rule or (m % 4 == 0 and (m * m + n * n) % 25 == 0):
                out.add((m, n))
    return out


def main():
    a = rd(sys.argv[1], True); b_all = rd(sys.argv[2], False); b = rd(sys.argv[2], True)
    print('no-rule survivors with 4|m and 25|m^2+n^2: %d  rule survivors: %d  rule survivors violating the rule: %d'
          % (len(a), len(b_all), len(b_all - b)))
    if a == b_all:
        print('identical'); return 0
    print('DIFFERENT: %d only without rule, %d only with rule' % (len(a - b_all), len(b_all - a))); return 1


if __name__ == '__main__':
    sys.exit(main())
