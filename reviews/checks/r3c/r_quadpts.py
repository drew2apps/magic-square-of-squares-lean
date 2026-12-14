# Written with Claude (an AI model). Search for non-hyperelliptic quadratic points on H: w^2 = F8(t) over Q(i):
# functions w - p(t), deg p <= 4, through 6 known Q(i)-points (one per t in {0,1,-1,i,-i,oo}); residual degree 2.
import cypari2, itertools, sys
pari = cypari2.Pari(); pari.allocatemem(10**9)
def search(r, s):
    s1=r*r-s*s; s2=2*r*s; ab=s1*s1-s2*s2; M=s1*s2
    pari(f's1={s1}; s2={s2}; ab={ab}; M={M}; F8=-M^2*t^8+(s1^4+s2^4)*t^4-M^2')
    tv = ['0','1','-1','I','-I']; w0 = [f'I*{M}', f'{ab}', f'{ab}', f'{ab}', f'{ab}']
    found = []
    for signs in itertools.product((1,-1), repeat=6):
        a4 = f'({signs[5]})*I*{M}'
        rows = []; rhs = []
        for j in range(5):
            rows.append(f'[({tv[j]})^3,({tv[j]})^2,({tv[j]}),1]'); rhs.append(f'({signs[j]})*({w0[j]}) - {a4}*({tv[j]})^4')
        A = pari('[' + ';'.join(r_[1:-1] for r_ in rows) + ']'); B = pari('[' + ','.join(rhs) + ']~')
        try:
            sol = pari.matsolve(A[:4,:] if False else pari(f'{A}[1..4,]'), pari(f'{B}[1..4]'))
        except Exception:
            continue
        # check 5th condition
        chk = pari(f'{A}[5,]*{sol} - {B}[5]')
        if chk != 0: continue
        p = pari(f'{a4}*t^4 + {sol}[1]*t^3 + {sol}[2]*t^2 + {sol}[3]*t + {sol}[4]')
        R = pari(f'({p})^2 - F8')
        Q = pari(f'({R}) / (t*(t^4-1))')
        fac = pari(f'factor({Q}, I)') if False else None
        found.append((signs, str(p), str(Q), str(pari(f'poldegree({Q})'))))
    return found
if __name__ == '__main__':
    r, s = int(sys.argv[1]), int(sys.argv[2])
    for f in search(r, s): print(f)
