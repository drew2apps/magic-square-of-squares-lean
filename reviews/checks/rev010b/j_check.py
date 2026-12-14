# Written with Claude (an AI model). rev010_B: independent check of the J counterexample tau=10+7i, sigma=468+379i.
# Definitions re-derived from push2_joint.md step 1 / push_lawAB criterion; own code; PARI for factoring and isprime.
import cypari2, sys
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
def fac(n):
    f = pari.factor(abs(n)); ps=[int(p) for p in f[0]]; es=[int(e) for e in f[1]]
    for p in ps: assert pari.isprime(p)  # certified primality
    return dict(zip(ps,es))
def core(n):
    c=1
    for p,e in fac(n).items():
        if e%2: c*=p
    return c
def leg(a,p): return int(pari.kronecker(a,p))
def data(r,s):
    s1, s2 = r*r-s*s, 2*r*s
    a, b = s1+s2, s1-s2
    N = r*r+s*s
    W = s1**8+14*s1**4*s2**4+s2**8
    return s1,s2,a,b,N,W
def KA_ok(c, r, s):
    s1,s2,a,b,N,W = data(r,s)
    # c supported on primes of ab, and (c/p)=1 at primes p=1 mod 4 of s1 s2 N W
    for p in fac(c): assert (a*b) % p == 0, ("support", p)
    ps = set(fac(s1*s2))|set(fac(N))|set(fac(W))
    bad = [p for p in sorted(ps) if p%4==1 and leg(c,p)!=1]
    return bad, sorted(p for p in ps if p%4==1)
def KB_ok(c, r, s):
    s1,s2,a,b,N,W = data(r,s)
    for p in fac(c): assert (s1*s2) % p == 0 and p%8 in (1,7), ("support", p)
    ps = set(fac(a*b))|set(fac(N))|set(fac(W))
    bad = [p for p in sorted(ps) if p%4==1 and leg(c,p)!=1]
    return bad, sorted(p for p in ps if p%4==1)
r,s,p,q = [int(x) for x in sys.argv[1:5]] if len(sys.argv)>4 else (10,7,468,379)
T = data(r,s); S = data(p,q)
abT, s1s2T = abs(T[2]*T[3]), abs(T[0]*T[1])
abS, s1s2S = abs(S[2]*S[3]), abs(S[0]*S[1])
# at a W-point (t1,t2) = (s1(sigma), s2(sigma)): content-form classes
import math
G1 = math.gcd(abT, s1s2S); G2 = math.gcd(s1s2T, abS)
g, gp = core(G1), core(G2)
h = core(abT//G1); hp = core(abS//G2)
print("tau",(r,s),"s1,s2,a,b,N =",T[:5],"fac ab",fac(abT),"fac s1s2",fac(s1s2T),"fac W",fac(T[5]))
print("sigma",(p,q),"s1,s2,a,b,N =",S[:5],"fac ab",fac(abS),"fac s1s2",fac(s1s2S),"fac N",fac(S[4]))
print("G1",G1,"G2",G2,"g",g,"g'",gp,"h",h,"h'",hp)
res = {}
res['h in K_A(tau)'] = KA_ok(h, r, s)
res["g' in K_B(tau)"] = KB_ok(gp, r, s)
res['g in K_B(sigma)'] = KB_ok(g, p, q)
res["h' in K_A(sigma)"] = KA_ok(hp, p, q)
nsym = 0
for k,(bad,ps) in res.items():
    nsym += len(ps)
    print(k, "failing primes:", bad, " (#primes p=1 mod 4 tested:", len(ps), ")")
print("total symbols", nsym, "PASS" if all(not v[0] for v in res.values()) else "FAIL")
# Cross-check gcd form: e = core gcd(ab, t1 t2) equals product of contents of Z1, Z2 computed directly
s1,s2,a,b,N,W = T; t1,t2 = S[0],S[1]
c1 = math.gcd(a*t1, b*t2); c2 = math.gcd(b*t1, a*t2)
c3 = math.gcd(s1*(t1+t2), s2*(t1-t2)); c4 = math.gcd(s1*(t1-t2), s2*(t1+t2))
def oddcore(n):
    while n%2==0: n//=2
    return core(n)
print("content check: core(c1 c2) odd =", oddcore(c1*c2), " vs g =", g, "; core(c3 c4) odd =", oddcore(c3*c4), " vs g' =", gp)
