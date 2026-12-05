# Written by an AI model (ms), not read by a person.
# H^1(G, N), G = Gal(Q(zeta8)/Q) = <a, b>, N = lattice of the 400 known curves in Num(V~) (= Gram . Z^400 with the
# permutation action), and H^1 of the three cyclic subgroups. Exact integer linear algebra in PARI.
import json, cypari2
pari = cypari2.Pari(); pari.allocatemem(2500*10**6)
D = json.load(open("gram400.json")); M = D["M"]; pa = D["pa"]; pb = D["pb"]; n = len(M)
G = pari.matrix(n, n, [M[i][j] for i in range(n) for j in range(n)])
rows = json.load(open("N_basis.json"))   # HNF rows (python-flint): Z-basis of the image lattice Gram.Z^400 ~ N
r = len(rows); H = pari.matrix(n, r, [rows[k][i] for i in range(n) for k in range(r)]); print("rank of N:", r)
def permmat(p):
    return pari.matrix(n, n, [1 if p[j] == i else 0 for i in range(n) for j in range(n)])   # e_j -> e_p(j)
def act(p):
    # matrix of the action on the basis H: P*H = H*A, A integral
    PH = permmat(p) * H
    A = pari.matsolve(H, PH) if False else None
    # H has full column rank r: solve via a left inverse on r independent rows
    A = pari("(H, PH) -> matinverseimage(H, PH)")(H, PH)
    assert H * A == PH
    return A
A = act(pa); B = act(pb); I = pari.matid(r)
assert A*A == I and B*B == I and A*B == B*A
def h1_cyclic(S):
    # H^1(C2, N) = ker(1+S) / im(S-1)
    Kr = pari.matkerint(I + S)            # columns: Z-basis of ker(1+S)
    Im = S - I
    # express im(S-1) in the basis Kr, then SNF
    C = pari("(K, X) -> matinverseimage(K, X)")(Kr, Im)
    assert Kr * C == Im
    d = pari.matsnf(C)
    k = int(pari.matsize(Kr)[1])
    inv = [int(x) for x in d if int(x) != 1]
    return k, inv
for name, S in (("a (i -> -i)", A), ("b (sqrt2 -> -sqrt2)", B), ("ab", A*B)):
    k, inv = h1_cyclic(S)
    print("H^1(<%s>, N): rank of ker(1+s) = %d, invariants %s" % (name, k, [x for x in inv if x != 0] or "0"),
          " (zeros mean Z factors:", inv.count(0), ")")
# H^1(G, N) by crossed homomorphisms: f(a)=x, f(b)=y with (1+A)x = 0, (1+B)y = 0, (1-B)x = (1-A)y
Z = pari.matconcat(pari("(A,B,I,r) -> [I+A, matrix(r,r); matrix(r,r), I+B; I-B, -(I-A)]")(A, B, I, r))
Kz = pari.matkerint(Z)
Bd = pari.matconcat(pari("(A,B,I) -> [A-I; B-I]")(A, B, I))
C = pari("(K, X) -> matinverseimage(K, X)")(Kz, Bd)
assert Kz * C == Bd
d = pari.matsnf(C)
inv = [int(x) for x in d if int(x) != 1]
print("H^1(G, N): rank of Z^1 =", int(pari.matsize(Kz)[1]), " invariants of Z^1/B^1:", [x for x in inv] or "0")
