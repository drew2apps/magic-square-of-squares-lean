# Written with Claude (an AI model). Symbolic (sympy, t = r/s) checks: conj(G) = iG and image of P_tri = -2G,
# identically in t; kappa = (1+i)G + (0,0) identically.
import sys
sys.argv = ['x', '0']
exec(open('r_box16.py').read().split("if __name__ == '__main__':")[0])
G = fwd(I, 1); iG = mI(G)
cG = [simp(G[0].subs(I, -I)), simp(G[1].subs(I, -I))]
print('conj(G) == iG identically:', simp(cG[0]-iG[0]) == 0 and simp(cG[1]-iG[1]) == 0)
ch = sp.expand(s1**2 + s2**2)
Pt = [ch**2/4, ch*(ab**2 - 4*M**2)/8]
print('P_tri on E_n:', simp(Pt[1]**2 - Pt[0]**3 + n**2*Pt[0]) == 0)
PtS = [simp(2*I*Pt[0]), simp((2*I-2)*Pt[1])]
m2G = neg(mul(G, 2))
print('image of P_tri == -2G identically:', simp(PtS[0]-m2G[0]) == 0 and simp(PtS[1]-m2G[1]) == 0)
kap = [simp(4*M**2), simp(4*M**2*ch)]
k2 = add(add(G, iG), [sp.Integer(0), sp.Integer(0)])
print('kappa == (1+i)G + (0,0) identically:', simp(kap[0]-k2[0]) == 0 and simp(kap[1]-k2[1]) == 0)
