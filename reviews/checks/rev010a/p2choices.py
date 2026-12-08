# Written with Claude (an AI model). Reviewer A. List subset/sign choices giving an irreducible residual cubic.
import sys, itertools
import cypari2
pari = cypari2.Pari()
r, s = int(sys.argv[1]), int(sys.argv[2])
pari(f'r={r}; s={s}; s1=r^2-s^2; s2=2*r*s; M=s1*s2; ab=s1^2-s2^2; ii=Mod(a,a^2+1); K=nfinit(a^2+1);')
pari('F8(z) = (s1^2 - s2^2*z^4)*(s1^2*z^4 - s2^2)'); pari('Wv(z) = if(z == 0, ii*M, ab*Mod(1,a^2+1))')
names = {'0': '0', '1': '1', '-1': '-1', 'I': 'ii', '-I': '-ii'}
found = []
for ts in itertools.combinations(['0', '1', '-1', 'I', '-I'], 4):
    for eps in itertools.product([1, -1], repeat=4):
        if eps[0] != 1: continue      # overall sign symmetry w -> -w with einf
        for einf in (1, -1):
            pari('TSm = [' + ','.join(names[t] + '*Mod(1,a^2+1)' for t in ts) + ']; EPS = ' + str(list(eps)) + f'; EINF = {einf};')
            pari('''a4c = EINF*ii*M; mat = matrix(4,4,j,k, TSm[j]^(4-k)); rhs = vector(4,j, EPS[j]*Wv(TSm[j]) - a4c*TSm[j]^4)~;
              sol = matsolve(mat, rhs); pp = a4c*x^4 + sol[1]*x^3 + sol[2]*x^2 + sol[3]*x + sol[4];
              num = pp^2 - F8(x); den = prod(j=1,4, x - TSm[j]); cub = num \\ den; remd = num % den;''')
            if int(pari('poldegree(cub)')) == 3 and int(pari('matsize(nffactor(K, lift(cub)))[1]')) == 1:
                found.append((','.join(ts) + ':' + ','.join(map(str, eps)) + f';{einf}', str(pari('lift(cub)'))[:60]))
for f in found: print(f[0], '   ', f[1])
print(len(found))
