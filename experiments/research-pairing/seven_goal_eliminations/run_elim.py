"""Written by an AI model, not read by a person.

Runs the eliminations of statements 7C-P (strip type I, "pinch") and 7G-S (strip types II, III) on every open sign
pattern of the non-side supports of ../seven_goal_residual/residual_k6_l6_round13.txt, in the two stages of elim7.py
(modular certificate 7G-E-1, then exact resultants for the surviving constants), and enumerates the "bounded"
alternatives directly (7G-E-4).  Writes, next to this script:
    elim_checkpoint.txt            every system: number of constants, survivors of stage 1, stage-2 result (JSON after line 1)
    run_elim.txt                   per support, per sign pattern, per pair of factors: status and counts
    residual_k6_l6_round13b.txt    the residual list after this round
    closed_round13b.txt            the supports closed here, method per sign pattern
Run from the repository root (33 min with an empty checkpoint, about 1 min with the delivered one; progress on
stderr):
    python3 -I experiments/research-pairing/seven_goal_eliminations/run_elim.py
The result does not depend on whether the checkpoint is present (every entry is a deterministic function of its key).
"""
import sys, pathlib, re, json, time
from fractions import Fraction as Fr
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / 'hourglass_fixed_prime_power'))
import elim7
from elim7 import (case_data, factor_polys, normal_form, strip_exponents, constants, System, exact_points,
                   infeasible, floor_ineqs, c2_ineqs, no_prime_pair, ineq_q_le, ineq_p_le, has_exceptional, exceptional_ok)
from cyc7 import holds
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9, 3*10**9, silent=True)

MAX_PRIMES = 40            # stage 1 uses the first 40 primes = 3 mod 4 above 40 (43 ... 499)
# Stage 2 is run for every system (no cap in the delivered run); a cap can be put here.
def exact_allowed(k, l, typ, A, B):
    return True

CKPT = HERE / 'elim_checkpoint.txt'       # first line: the notice; the rest: JSON
NOTICE = "Written by an AI model, not read by a person."
ckpt = json.loads(CKPT.read_text().split('\n', 1)[1]) if CKPT.exists() else {}
def save():
    CKPT.write_text(NOTICE + '\n' + json.dumps(ckpt, indent=0, sort_keys=True) + '\n')

def run_system(key, S, L1, L2):
    """returns dict(status = 'closed' / 'points' / 'undecided' / 'not computed', nconst, survivors, exact)"""
    if key in ckpt and ckpt[key].get('status') != 'not computed': return ckpt[key]
    if key not in ckpt:
        ks = constants(S.typ, S.A, S.B, L1, L2)
        allk = [s*c for c in ks for s in (1, -1)]
        t0 = time.time()
        alive, cert, used = S.sieve(allk, max_primes=MAX_PRIMES)
        ent = {'nconst': len(allk), 'survivors': [int(c) for c in alive], 'maxprime': max(cert.values()) if cert else 0,
               'exact': {}, 'status': 'not computed'}
        print(f"  [stage 1] {key}: {len(allk)} constants, {len(alive)} left, {time.time()-t0:.1f} s", file=sys.stderr, flush=True)
        ckpt[key] = ent
    ent = ckpt[key]
    if not exact_allowed(S.k, S.l, S.typ, S.A, S.B) and ent['survivors']:
        return ent
    t0 = time.time(); Rp, U, V = S.pari_polys(pari); st = 'closed'
    for c in ent['survivors']:
        if str(c) in ent['exact']: continue
        pts = exact_points(pari, Rp, U, V, c, elim='t' if S.typ == 'III' else 'r')
        ent['exact'][str(c)] = 'undecided' if pts is None else [[str(x), str(y)] for x, y in pts]
    for c in ent['survivors']:
        v = ent['exact'][str(c)]
        if v == 'undecided': st = 'undecided'
        elif v and st == 'closed': st = 'points'
    ent['status'] = st
    save()
    print(f"  [exact] {key}: {len(ent['survivors'])} constants, {time.time()-t0:.1f} s, {st}", file=sys.stderr, flush=True)
    return ent

# ---------------------------------------------------------------- bounded alternatives: direct enumeration
from hgfix import gauss_prime, gpow, gconj, xdev
def upper_bound(cons, which):
    """smallest power of two B with 'p >= B' (which = 0) or 'q >= B' (which = 1) infeasible; None if none <= 2^40."""
    for e in range(3, 41):
        B = 2**e
        extra = (Fr(-1), Fr(0), Fr(1, B)) if which == 0 else (Fr(0), Fr(-1), Fr(1, B))
        if infeasible(cons + floor_ineqs() + [extra]) is not None: return B
    return None
def is_prime(n): return n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))
def enumerate_bounded(k, l, lines, eps, cons):
    """all pairs of distinct primes p, q = 1 mod 4 satisfying the inequalities; exact test of the relation for sigma
    and its conjugate.  Returns (number of pairs, number of relation zeros) or None if the box is too large."""
    P = upper_bound(cons, 0); Q = upper_bound(cons, 1)
    if P is None or Q is None or P*Q > 2**24: return None
    npairs = 0; zeros = 0
    for p in range(5, P, 4):
        if not is_prime(p): continue
        pi = gauss_prime(p); pw = [gpow(pi, i) for i in range(4*k + 1)]
        for q in range(5, Q, 4):
            if q == p or not all(holds(c, p, q) for c in cons) or not is_prime(q): continue
            npairs += 1
            for sg in (gauss_prime(q), gconj(gauss_prime(q))):
                sw = [gpow(sg, i) for i in range(4*l + 1)]
                if sum(e*xdev(p, k, pw, q, l, sw, m, n) for e, (m, n) in zip(eps, lines)) == 0: zeros += 1
    return npairs, zeros, P, Q

# ---------------------------------------------------------------- one sign pattern
def analyse(shape, k, l, data, eps, out):
    """status of the pattern: ('closed', methods) or ('open', reasons).  Appends report lines to out."""
    (nq, sq, h), (npp, sp_, j), base, lines = case_data(shape, k, l, data, eps)
    methods = set(); reasons = set(); cache = {}
    for i1, (d1, L1, F1) in enumerate(factor_polys(nq, sq)):
        for i2, (d2, L2, F2) in enumerate(factor_polys(npp, sp_)):
            cons = base + [ineq_q_le(2*h, L1, Fr(d1, 2)), ineq_p_le(2*j, L2, Fr(d2, 2))]
            if infeasible(cons + floor_ineqs()) is not None or no_prime_pair(cons): continue
            if infeasible(cons + floor_ineqs() + c2_ineqs(k, l)) is not None: methods.add('C2'); continue
            types = [t for t in ('I', 'II', 'III') if strip_exponents(t, k, l, j, h, d1, d2) is not None]
            head = f"      factors #{i1} (deg {d1}), #{i2} (deg {d2}):"
            done = False; notes = []
            for typ in types:
                ck = (typ, i1 if typ != 'III' else None, i2 if typ != 'II' else None)
                if ck not in cache:
                    key = f"{shape} k={k} l={l} {data} {eps} type {typ} F1#{i1 if typ != 'III' else '-'} F2#{i2 if typ != 'II' else '-'}"
                    S = System(k, l, lines, eps, F1, F2, typ)
                    cache[ck] = (run_system(key, S, L1, L2), S)
                ent, S = cache[ck]
                note = (f"type {typ} exponents ({S.A}, {S.B}): {ent['nconst']} constants, {ent['nconst'] - len(ent['survivors'])} excluded by 7G-E-1 "
                        f"(largest prime used {ent['maxprime']}), {len(ent['survivors'])} by resultant: {ent['status']}")
                notes.append(note)
                if ent['status'] == 'closed':
                    methods.add({'I': 'pinch', 'II': 'stripII', 'III': 'stripIII'}[typ]); done = True; break
            if done: out.append(head + ' ' + notes[-1]); continue
            if types:
                out.append(head + ' ' + '; '.join(notes) + ': OPEN')
                reasons.add('not computed' if all('not computed' in x for x in notes) else 'undecided'); continue
            A1 = Fr(4*h, d1); A2 = Fr(l - h, k); B1 = Fr(d2, 4*j)
            lo = max(A1, A2); hi = min(B1, Fr(l, k - j)) if k > j else B1
            if lo > hi:
                en = enumerate_bounded(k, l, lines, eps, cons)
                if en is None:
                    out.append(head + f" bounded (theta >= {lo} and <= {hi}), box too large: OPEN"); reasons.add('bounded, not enumerated')
                else:
                    out.append(head + f" bounded (theta >= {lo} and <= {hi}): p < {en[2]}, q < {en[3]}, {en[0]} pairs of primes satisfy the inequalities, relation zero {en[1]} times")
                    if en[1] == 0: methods.add('enum')
                    else: reasons.add('relation zero in the enumeration')
            else:
                out.append(head + f" genuine cone {lo} <= theta <= {hi}: OPEN"); reasons.add('cone')
    if has_exceptional(nq) or has_exceptional(npp):
        if not (exceptional_ok(nq, l) and exceptional_ok(npp, k)): reasons.add('prime dividing the index')
        else: methods.add('C2')
    if reasons: return 'open', sorted(reasons)
    return 'closed', sorted(methods) if methods else ['proof']

if __name__ == '__main__':
    T0 = time.time()
    src = (HERE.parent / 'seven_goal_residual' / 'residual_k6_l6_round13.txt').read_text().splitlines()
    entries = []
    for ln in src:
        if '|' not in ln or not re.match(r'\s*\d', ln): continue
        f = [x.strip() for x in ln.split('|')]
        k, l = map(int, f[0].split()); vecs = [tuple(map(int, x.split(','))) for x in re.findall(r'\(([^)]*)\)', f[1])]
        entries.append((k, l, f[1], vecs, f[2], [x.strip() for x in f[3].split(';')]))
    order = sorted(range(len(entries)), key=lambda i: (entries[i][0] + entries[i][1], i))
    report = {}; newline = {}; closed = {}
    for i in order:
        k, l, vtxt, vecs, fam, pats = entries[i]
        if 'side' in fam:
            newline[i] = f"{k} {l} | {vtxt} | {fam} | " + '; '.join(pats); continue
        rep = [f"{k} {l} | {vtxt} | {fam}"]; newp = []; all_closed = True; meth = set()
        for pt in pats:
            m = re.match(r'\(([-\d, ]+)\):(.*)', pt); eps = tuple(map(int, m.group(1).split(','))); st = m.group(2)
            if not st.startswith('OPEN'): newp.append(pt); continue
            shape, data, e = normal_form(k, l, vecs, eps, fam)
            out = []
            res, info = analyse(shape, k, l, data, e, out)
            rep.append(f"   {eps} [normal form {shape} {data} signs {e}]: {'CLOSED by ' + '+'.join(info) if res == 'closed' else 'OPEN (' + ', '.join(info) + ')'}")
            rep += out
            if res == 'closed': newp.append(f"{eps}:r13b CLOSED 7G-E({'+'.join(info)})"); meth |= set(info)
            else: newp.append(f"{eps}:OPEN[{', '.join(info)}]"); all_closed = False
        report[i] = rep
        line = f"{k} {l} | {vtxt} | {fam} | " + '; '.join(newp)
        if all_closed: closed[i] = (line, meth)
        else: newline[i] = line
        save()
        print(f"[{time.time()-T0:.0f} s] {k} {l} | {vtxt}: {'CLOSED ' + '+'.join(sorted(meth)) if all_closed else 'open'}", file=sys.stderr, flush=True)
    save()
    # ---------------------------------------------------------------- outputs
    head = ["Written by an AI model, not read by a person.",
            "Residual supports, k <= 6, l <= 6, one representative per sigma <-> sigmabar class, after round 13b (seven_goal_eliminations).",
            "Columns as in residual_k6_l6_round13.txt; new: 'r13b CLOSED 7G-E(methods)' with methods among C2 (the sweep), pinch",
            "  (statement 7C-P, strip type I), stripII, stripIII (statement 7G-S), enum (7G-E-4: bounded alternative enumerated);",
            "  OPEN[cone] = some pair of first-step factors gives a genuine cone (no other reason for OPEN occurs on non-side supports)."]
    (HERE / 'residual_k6_l6_round13b.txt').write_text('\n'.join(head + [newline[i] for i in sorted(newline)]) + '\n')
    (HERE / 'closed_round13b.txt').write_text('\n'.join(["Written by an AI model, not read by a person.",
        "Supports of the round-13 residual list closed in round 13b, with the method per sign pattern."] + [closed[i][0] for i in sorted(closed)]) + '\n')
    print("Written by an AI model, not read by a person.")
    for i in sorted(report): print('\n'.join(report[i]))
    fam_of = lambda i: 'side' if 'side' in entries[i][4] else entries[i][4]
    def tally(idx, f):
        d = {}
        for i in idx: d[f(i)] = d.get(f(i), 0) + 1
        return dict(sorted(d.items()))
    def kind(ms): return 'enum' if 'enum' in ms else ('stripII/III' if ms & {'stripII', 'stripIII'} else ('pinch' if 'pinch' in ms else 'C2'))
    print()
    print("supports in the round-13 list:", len(entries), tally(range(len(entries)), fam_of))
    print("supports closed here:", len(closed), tally(closed, fam_of), " by strongest method used:", tally(closed, lambda i: kind(closed[i][1])))
    print("supports closed here by set of methods:", tally(closed, lambda i: '+'.join(sorted(closed[i][1]))))
    print("supports closed here by k + l:", tally(closed, lambda i: entries[i][0] + entries[i][1]))
    print("supports still open:", len(newline), tally(newline, fam_of))
    print("supports still open by k + l:", tally(newline, lambda i: entries[i][0] + entries[i][1]))
    pat = {}
    for i in list(newline) + list(closed):
        for x in (newline.get(i) or closed[i][0]).split('|')[3].split(';'):
            st = x.split(':', 1)[1].strip()
            lab = 'closed before' if st.startswith(('r10', 'r13 ', '7C-')) else ('closed here' if st.startswith('r13b') else st)
            pat[lab] = pat.get(lab, 0) + 1
    print("sign patterns:", dict(sorted(pat.items())))
    nsys = len(ckpt); nconst = sum(v['nconst'] for v in ckpt.values()); nsurv = sum(len(v['survivors']) for v in ckpt.values())
    bad = [k_ for k_, v in ckpt.items() if v['status'] in ('points', 'undecided')]
    print("systems:", nsys, " constants:", nconst, " excluded by the modular certificate:", nconst - nsurv, " sent to resultants:", nsurv,
          " systems with an admissible rational point or undecided:", len(bad))
    ok = (len(entries) == 86 and len(closed) + len(newline) == 86 and not bad
          and set(pat) <= {'closed before', 'closed here', 'OPEN[cone]', 'OPEN-side(mu = +3)'})
    print("# matches" if ok else "# DIFFERS")
