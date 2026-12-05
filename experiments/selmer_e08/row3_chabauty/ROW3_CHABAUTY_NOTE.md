# Row (13899,1180): why elliptic Chabauty over Q(i) does not close it

Written by an AI model (Claude) on 4 Dec 2026. Not read by a person.
Every result below is tier D (computed, not formalised). Each line says
whether one program or two independent programs gave it, and whether it
assumes Sha is finite.

## Question

The "past the wall" doc says row (13899,1180) "needs elliptic Chabauty over
Q(i) to finish, which needs Magma". The repo already closes this row at tier D
through its partner (15079,12719) (census-extended README). This note asks
whether the Chabauty route would give a second, independent closure.

Answer: no. The route is blocked by rank, not by software. Magma would not help.

## The curve

C : y^2 = G1 G2 G3 over Q, genus 2, with
G1 = t^2+1, G2 = 1392400 t^2 + 193182201,
G3 = 194574601 t^2 - 65603280 t + 194574601.
All six roots lie in K = Q(i):
t1 = i, t2 = 13899 i/1180, t3 = (32801640 + 191789801 i)/194574601,
and their conjugates t1b, t2b, t3b. Known points: the two at infinity,
t = 0, t = +1, t = -1.

## Findings

1. **The cubic models in row3_qi are unsound for Chabauty (by hand).**
   With t = a/b, the affine class of t - theta is delta * b, not delta. So any
   product of an odd number of linear factors picks up the unknown class of b.
   A model that drops it (the cubic curves in row3_chabauty_t-1.m and
   row3_ellchab.m) misses every point whose denominator b is not a square up
   to sign. Only the quartic curves D_S : delta_S w^2 = prod_{s in S}(t - s),
   with |S| = 4, are valid. Each is a genus-1 curve over K, and moving one
   root to infinity gives an elliptic curve E_S / K.

2. **Chabauty on C over Q fails (one program, PARI/GP).**
   rank J(Q) >= 2 from the x - T map (jimg.gp). J has no real multiplication
   over Q (rm.gp: the cores of a^2 - 4b + 8p vary over p from 11 to 397).
   So classical Chabauty needs rank <= 1 and quadratic Chabauty needs rank 2
   with RM; neither applies.

3. **All 12 quartic curves E_S / K have rank >= 1 (one program, exact).**
   The t0 point gives an independent non-torsion class in E(K)/2E(K)
   (lb.gp, lb.out). Torsion is (Z/2)^2 on all 24 (12 subsets, t0 = +-1)
   (tors.gp).

4. **Ten of the twelve have even rank >= 2 if Sha is finite.**
   Their root numbers are +1 (tors.gp) and their 2-Selmer bounds are even
   and >= 4. With rank >= 1 known and root number +1, rank >= 2 if Sha is
   finite; unconditionally, the 2^infinity-Selmer rank is >= 2.
   Elliptic Chabauty needs rank < [K:Q] = 2, so it cannot run on these.

5. **The last pair: {t1, t2, t2b, t3} and its conjugate {t1b, t2, t2b, t3b}.**
   Root number -1, so rank is odd and could be 1. But the 2-Selmer bound is
   large:

   | t0 | qi_sel2.py | sel.gp (second program) |
   |---|---|---|
   | +1 | 9 | 9 |
   | -1 | 7 | 7 |

   Rank 1 would need dim Sha[2] >= 6 (t0 = -1) or >= 8 (t0 = +1). No
   2-descent can show rank 1 here, and higher descents over Q(i) at this
   height are far beyond reach. If the rank is 3 or more, Chabauty is dead on
   this pair too.

6. **Nothing else at the 2-cover level helps (by hand).**
   Jac(D_t0) has dimension 17 over Q: J (dimension 2), three Q-curves, and six
   Weil restrictions R(E_S). Every genus-1 quotient over K is isogenous to one
   of the E_S above. So any Chabauty argument at this level needs rank 1 on
   the last pair, which item 5 says no 2-descent can show.

## Cross-checks between the two Selmer programs

Both programs agree on all twelve 2-Selmer bounds compared.
The first run of sel.gp undersampled some local images (lines marked WARNING
in selrun.out); those bounds were invalid underestimates. The rerun with heavier
sampling (selrun2.out, no warnings) gave 7, 6, 10, 7, 9, matching qi_sel2.py
on every case. The other seven cases in selrun.out ran without a warning and
also match (9, 4, 4, 4, 4, 6, 8). Item 5 rests on two independent programs. For item 4,
the second program covered four of the five conjugate pairs with root number +1
(a curve and its complex conjugate have the same bound, by hand). The pair
{t1, t1b, t2, t3b} / {t1, t1b, t2b, t3} rests on qi_sel2.py alone. All of these
are upper bounds, and the rank conclusions still assume Sha is finite where
item 4 says so.

## What would close the row a second way

- Chabauty at a 4-cover level over a larger field, where some quotient might
  have small rank. Not tried; the fields get large fast.
- Mordell-Weil sieve plus a rank bound from a 4- or 8-descent on the last
  pair. Not available in PARI; not clear Magma does it at this height.
- Or keep the existing tier-D closure through (15079,12719), which this note
  does not change.

## Files

- jimg.gp: rank J(Q) >= 2.
- rm.gp: no real multiplication.
- q.gp, j2.gp: the Q-rational quotients and which subsets have rational j.
- lb.gp, lb.out: exact rank >= 1 on all 24 curves.
- tors.gp, tors.out: torsion and root numbers.
- sel.gp: second 2-Selmer program over Q(i). selrun.gp/selrun.out (first run,
  lighter sampling, earlier version of sel.gp), selrun2.gp/selrun2.out
  (rerun of the warned cases with the sampling in this copy of sel.gp).
- SHA256SUMS.

Run with PARI/GP 2.15 or later: `gp -q FILE.gp < /dev/null` from this folder.
row3_qi is unchanged.
