# Written with Claude (an AI model). The routes (curve E, constant c, source curve) used for Demjanenko-Manin on the
# bad fibres F_tau. Each route: E: Y^2 = (X - e1)(X - e2)(X - e3) with integer roots, and two maps from a quotient
# of F_tau with X1 = c*t^2, X2 = c/t^2 (so X1*X2 = c^2), t a coordinate on P^1 with x = t (routes E1, H12) or
# x = (t-1)/(t+1) (route E3).
from fractions import Fraction as Fr
BAD=[(4,1),(5,2),(8,7),(9,4),(10,1),(10,3),(11,2),(11,8),(11,10),(12,7),(12,11),(13,6),(13,8),(13,10)]
def params(r,s):
    s1,s2=r*r-s*s,2*r*s; A,B=s1+s2,s1-s2; N=s1*s1+s2*s2; M=s1*s1-s2*s2
    return s1,s2,A,B,N,M
def route(name,r,s):
    s1,s2,A,B,N,M=params(r,s)
    if name=='E1':   # E_T1 ~ E1w = E2w; source D1: C1*Wt, C2*Wt squares; X = A^2 x^2
        return dict(es=(0,-A*A,-B*B),c=A*A,xmap='id')
    if name=='E3':   # E_T3 ~ E3w = E4w; source D3: C3*Wt, C4*Wt squares; x = (z-1)/(z+1), X = 2 s1^2 z^2
        return dict(es=(0,-2*s1*s1,-2*s2*s2),c=2*s1*s1,xmap='mob')
    if name=='H12':  # E' from H12: y^2 = C1*C2*Wt; X = A^2 B^2 x^2
        return dict(es=(-A*A*B*B,-A**4,-B**4),c=A*A*B*B,xmap='id')
    raise KeyError(name)
def ainv(es):
    e1,e2,e3=es
    return (-(e1+e2+e3), e1*e2+e1*e3+e2*e3, -e1*e2*e3)
def five(r,s,x):
    """the five forms at x = t1/t2 (x a Fraction or None for infinity), scaled to integers (t1, t2) coprime"""
    s1,s2,A,B,N,M=params(r,s)
    if x is None: a,b=1,0
    else: a,b=x.numerator,x.denominator
    return [A*A*a*a+B*B*b*b, B*B*a*a+A*A*b*b, N*(a*a+b*b)+2*M*a*b, N*(a*a+b*b)-2*M*a*b, a*a+b*b]
def tx(t,xmap):
    """x from the route coordinate t (Fraction or None = infinity); returns Fraction or None (infinity)"""
    if xmap=='id': return t
    if t is None: return Fr(1)
    if t==-1: return None
    return (t-1)/(t+1)
