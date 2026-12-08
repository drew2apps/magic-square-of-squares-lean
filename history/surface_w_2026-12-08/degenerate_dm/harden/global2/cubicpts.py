# Written with Claude (an AI model). Cubic points on H: w - p(t) through five Q(i)-points (one per t-value, one
# t-value dropped); residual cubic; keep those irreducible over Q(i). Prints Qt (Gaussian-integer coefficients) and p.
import cypari2, itertools, sys
pari = cypari2.Pari(); pari.allocatemem(6*10**8)
r, s = int(sys.argv[1]), int(sys.argv[2])
s1=r*r-s*s; s2=2*r*s; ab=s1*s1-s2*s2; M=s1*s2
pari(f'F8=-({M})^2*x^8+(({s1})^4+({s2})^4)*x^4-({M})^2; nf=nfinit(a^2+1)')
tv = ['0','1','-1','a','-a']; w0 = [f'a*({M})', f'({ab})', f'({ab})', f'({ab})', f'({ab})']
cnt = 0
for drop in range(6):
    for signs in itertools.product((1,-1), repeat=6):
        if signs[drop] == -1: continue
        unk = ['c4','c3','c2','c1','c0']
        eqs = []
        for j in range(5):
            if j == drop: continue
            eqs.append(f'c4*({tv[j]})^4+c3*({tv[j]})^3+c2*({tv[j]})^2+c1*({tv[j]})+c0 - ({signs[j]})*{w0[j]}')
        if drop != 5: eqs.append(f'c4 - ({signs[5]})*a*({M})')
        # solve linear system over Q(a)
        A = pari('matrix(5,5,i,j,0)'); B = pari('vector(5)~')
        rows = []
        for e in eqs:
            pe = pari(e)
            rows.append([pari(f'polcoef({pe},1,{v})') for v in unk] + [pari(f'-subst(subst(subst(subst(subst({pe},c4,0),c3,0),c2,0),c1,0),c0,0)')])
        Am = pari('[' + ';'.join(','.join(str(x) for x in row[:5]) for row in rows) + ']')
        Bm = pari('[' + ','.join(str(row[5]) for row in rows) + ']~')
        Am = pari(f'Mod({Am}, a^2+1)'); Bm = pari(f'Mod({Bm}, a^2+1)')
        try: sol = pari.matsolve(Am, Bm)
        except Exception: continue
        sol = pari(f'lift({sol})')
        p = pari(f'{sol[0]}*x^4+{sol[1]}*x^3+{sol[2]}*x^2+{sol[3]}*x+{sol[4]}')
        R = pari(f'lift(Mod(({p})^2 - F8, a^2+1))')
        fa = pari(f'nffactor(nf, {R})')
        degs = [int(pari(f'poldegree({fa}[{k},1])')) for k in range(1, int(pari(f'matsize({fa})[1]'))+1)]
        if 3 in degs:
            k = degs.index(3) + 1
            q = pari(f'{fa}[{k},1]')
            den = pari(f'denominator(content(lift({q})))') if False else None
            q = pari(f'my(qq={q}); qq*denominator(content(subst(qq,a,0)))*denominator(content(polcoef(qq,1,a)))')
            print(drop, signs, 'Qt=', q, '| p=', p, '| factor degrees', degs, flush=True); cnt += 1
            if cnt >= 4: sys.exit()
