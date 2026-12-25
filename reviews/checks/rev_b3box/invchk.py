# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_b3box. INT094 added this line and made the machine paths relative; nothing else changed.
# invchk: exact identities behind the involution arguments for B_AB and B_AC (symbolic in t, X).
import cypari2; gp = cypari2.Pari()
gp('w; t; X; ii = Mod(w, w^2+1)')
gp('r = t; s = 1; a = r^2+2*r*s-s^2; b = r^2-2*r*s-s^2; s1 = r^2-s^2; s2 = 2*r*s')
gp('L = [s1+s2*X, s1-s2*X, s2+s1*X, -s2+s1*X, (1+ii)*(-ii*b)+(1+ii)*a*X, (1-ii)*(ii*a)+(1-ii)*b*X, (1+ii)*(-ii*a)+(1+ii)*b*X, (1-ii)*(ii*b)+(1-ii)*a*X]')
# names: 1 2 1b 2b 3 4 3b 4b
gp('cjL(f) = subst(lift(f), w, -w)*Mod(1, w^2+1)')
print('L_kb(X) == X conj(L_k)(1/X):', [bool(gp(f'L[{kb}] == X*subst(cjL(L[{k}]), X, 1/X)')) for k, kb in ((1,3),(2,4),(5,7),(6,8))])
gA = 'L[1]*L[2]*L[5]*L[6]'; gB = 'L[1]*L[2]*L[7]*L[8]'; gC = 'L[3]*L[4]*L[5]*L[6]'; gD = 'L[3]*L[4]*L[7]*L[8]'
sub = lambda f, e: f'subst({f}, X, {e})'
print('g_A(-X) == g_B(X):', bool(gp(f'{sub(gA, "-X")} == {gB}')))
print('X^4 g_A(1/X) == g_C(X):', bool(gp(f'X^4*{sub(gA, "1/X")} == {gC}')))
print('(L1 L2)(-X) == (L1 L2)(X):', bool(gp(f'{sub("L[1]*L[2]", "-X")} == L[1]*L[2]')))
FAB = 'L[5]*L[6]*L[7]*L[8]'; FAC = 'L[1]*L[2]*L[3]*L[4]'
print('C_AB form invariant under X -> -X:', bool(gp(f'{sub(FAB, "-X")} == {FAB}')), ' value at X=0 nonzero:', bool(gp(f'{sub(FAB, 0)} != 0')))
print('X^2 (L3 L4)(1/X) == (L3 L4)(X):', bool(gp(f'X^2*{sub("L[5]*L[6]", "1/X")} == L[5]*L[6]')))
print('C_AC form: X^4 F(1/X) == F(X):', bool(gp(f'X^4*{sub(FAC, "1/X")} == {FAC}')), ' F(1), F(-1) nonzero:', bool(gp(f'{sub(FAC,1)} != 0 && {sub(FAC,-1)} != 0')))
print('mu^2 = g_A(-1)/g_A(1) square in K(t)?  g_A(-1)/g_A(1) =', gp(f'factor(lift({sub(gA,-1)}/{sub(gA,1)}))') if False else gp(f'lift({sub(gA,-1)}/{sub(gA,1)})'))
print('g_C(1) == g_A(1):', bool(gp(f'{sub(gC,1)} == {sub(gA,1)}')))
