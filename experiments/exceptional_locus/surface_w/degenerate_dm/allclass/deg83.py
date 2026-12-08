# Written with Claude (an AI model). push4_allclass: (H-b) at the 8 degenerate real points of 8+3i (e0-model),
# same code as kill_run.py's degenerate block. Tier D.
import cypari2, math
pari = cypari2.Pari(); pari.allocatemem(800*10**6); pari('default(realprecision,60)')
r, s = 8, 3; s1, s2 = r*r - s*s, 2*r*s; ab = s1*s1 - s2*s2; m = s1*s2; ch = s1*s1 + s2*s2; n = m*ab
e0 = int(pari(f'core({abs(ab)})'))
hG = float(pari(f'ellheight(ellinit([0,0,0,-({n})^2,0]),[{ch}^2/4,{ch}*(({ab})^2-4*({m})^2)/8])/4'))
pari('K=nfinit(a^2+1)'); pari(f'E0=ellinit([0,0,0,-({e0}*{m})^2,0],K)')
for V, lab in [('1', '1'), ('-1', '-1'), ('a', 'i'), ('-a', '-i')]:
    yy2 = ab // e0
    y0 = pari(f'if(issquare({yy2}), sqrtint({yy2}), a*sqrtint(-({yy2})))')
    for sg in (1, -1):
        pari(f'yv={sg}*({y0}); Vv=Mod({V},a^2+1); Q=[{e0}*{s1}^2/Vv^2, {e0}^2*{s1}^2*yv/Vv^3]')
        ok = int(pari('ellisoncurve(E0,Q)'))
        pari('cQ=[Mod(subst(lift(Q[1]),a,-a),a^2+1), Mod(subst(lift(Q[2]),a,-a),a^2+1)]; icQ=[-cQ[1], Mod(a,a^2+1)*cQ[2]]')
        hQ = float(pari('ellheight(E0,Q)/2'))
        ps1 = float(pari('(ellheight(E0,elladd(E0,Q,cQ))/2 - 2*ellheight(E0,Q)/2)/4'))
        psi = float(pari('(ellheight(E0,elladd(E0,Q,icQ))/2 - 2*ellheight(E0,Q)/2)/4'))
        print(f'8+3i degenerate (1:{lab}) sign {sg:+d}: on E {ok} hhat(phi P) = {hQ:.10f} (Psi_1, Psi_i) = ({ps1:+.10f}, {psi:+.10f}) '
              f'|.| = {math.hypot(ps1, psi):.10f} hhat/2 = {hQ/2:.10f} h(G)/2 = {hG/2:.10f}', flush=True)
