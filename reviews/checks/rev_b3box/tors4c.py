# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_b3box. INT094 added this line and made the machine paths relative; nothing else changed.
import cypari2; gp = cypari2.Pari()
W = gp('ellfromeqn(y^2 - (x^4 - 8*x^3 + 248*x^2 - 928*x + 1168))'); E = gp.ellinit(W)
print('Y^2 = S4(v): Jacobian', W, 'rank', gp.ellrank(E), 'tors', gp.elltors(E), 'cond', gp.ellglobalred(E)[0])
for nm, ab in (('y^2 = x^3 - 16x', '[0,0,0,-16,0]'),):
    E2 = gp.ellinit(gp(ab)); print(nm, 'rank', gp.ellrank(E2), 'tors', gp.elltors(E2)[0])
# small search of rational points on Y^2 = S4(v)
pts = gp('hyperellratpoints(x^4 - 8*x^3 + 248*x^2 - 928*x + 1168, 10^4)')
print('rational points of Y^2 = S4(v), height <= 10^4:', pts)
