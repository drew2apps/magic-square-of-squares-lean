# Written by an AI model (m3v), not read by a person.
# Identify the kernel vector of v1c_m4_space.py: is -37*T5 + 1845*T6 (bundle basis of H_4) proportional to omega_4?
import cypari2, re
pari = cypari2.Pari(); pari.allocatemem(2*10**9, silent=True)
P = lambda s: pari(s)
lines = [l for l in open('bundle_data/sd_basis_m4.txt').read().split('\n')[1:] if l.strip()]
assert all(re.fullmatch(r'[0-9XY+\-*/^() \[\],]*', l) for l in lines)
P('[t, s, X, Y]')
B = [P(l) for l in lines]
P('cross(x,y) = [x[2]*y[3]-x[3]*y[2], x[3]*y[1]-x[1]*y[3], x[1]*y[2]-x[2]*y[1]]')
P('Nt(x,w) = my(E=x[1],al=x[2],be=x[3],w0=w[1],w1=w[2],w2=w[3]); '
  'E^2*w0^4 - al^2*w1^4 - be^2*w2^4 - 3*(al^2+be^2)*w1^2*w2^2 - 4*al*be*w1*w2*(w1^2+w2^2) + 3*E^2*w1^2*w2^2')
P('Den(x) = my(E=x[1],al=x[2],be=x[3]); E^2*prod(i=-1,1,prod(j=-1,1,if(i==0&&j==0,1,E+i*al+j*be)))')
P('x = [1-3*X-5*Y, X, Y]; dx = [-3*dX-5*dY, dX, dY]')
P('L2 = prod(i=-1,1,prod(j=-1,1,(1+(i-3)*X+(j-5)*Y)^2))')
P('W = Nt(x, cross(x,dx)) * L2 / Den(x)')       # = sum_j Pj dX^j dY^(4-j), should be polynomial
print('omega_4 * prod l^2 is polynomial in X,Y:', P('denominator(W)') == 1 or pari.poldegree(P('denominator(W)')) <= 0)
Wv = [P(f'polcoef(polcoef(W, {j}, dX), {4-j}, dY)') for j in range(5)]
K = [P(f'-37*({B[4][j]}) + 1845*({B[5][j]})') for j in range(5)]
ratios = [P(f'({K[j]})/({Wv[j]})') if Wv[j] != 0 else None for j in range(5)]
print('ratios (kernel combination)/omega_4 per component:', ratios)
# is omega_4 in the span of the six? solve
print('all ratios equal constant:', len(set(str(r) for r in ratios if r is not None)) == 1 and all(pari.poldegree(r) <= 0 for r in ratios if r is not None))
