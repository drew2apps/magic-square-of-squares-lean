# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_b3box. INT094 added this line and made the machine paths relative; nothing else changed.
# satchk: own check of the index of G+ (resp. G-) on rank-1 twists: ellsaturation to a larger bound, own closed forms.
import cypari2, json, random, time; gp = cypari2.Pari(); gp.allocatemem(800*10**6)
gp('P16(r,s) = r^16-72*r^14*s^2+124*r^12*s^4-888*r^10*s^6+1926*r^8*s^8-888*r^6*s^10+124*r^4*s^12-72*r^2*s^14+s^16')
gp('R16(r,s) = r^16+120*r^14*s^2+508*r^12*s^4-1080*r^10*s^6+1158*r^8*s^8-1080*r^6*s^10+508*r^4*s^12+120*r^2*s^14+s^16')
rows = [json.loads(l) for l in open('../../../experiments/exceptional_locus/surface_w/m4a_box/box_r40.jsonl')]
rows = [d for d in rows if 'err' not in d and (d.get('idx+') == 1.0 or d.get('idx-') == 1.0)]
random.seed(11); pick = random.sample(rows, 8); t0 = time.time()
for d in pick:
    R, S = d['r'], d['s']
    gp(f'r = {R}; s = {S}; a = r^2+2*r*s-s^2; b = r^2-2*r*s-s^2; NN = r^2+s^2; MA = -108*P16(r,s)*(a*b)^2; MB = 432*(a*b)^5*R16(r,s)')
    for tag, E, G in (('+', 'ellinit([0,0,0,MA,MB])', '[24*(r^4+s^4)*(a*b)^2, 108*(r^2-s^2)*NN^4*(a*b)^2]'),
                      ('-', 'ellinit([0,0,0,MA,-MB])', '[12*(r^4+6*r^2*s^2+s^4)*(a*b)^2, 216*r*s*NN^4*(a*b)^2]')):
        if d.get('idx' + tag) != 1.0: continue
        gp(f'E = {E}; G = {G}'); assert gp('ellisoncurve(E, G)')
        B = 1000
        sat = gp(f'iferr(alarm(100, ellsaturation(E, [G], {B})), e, 0)')
        if str(gp.type(sat)) != 't_VEC': print(R, S, tag, 'timeout'); continue
        ratio = float(gp(f'ellheight(E, G)/ellheight(E, {sat}[1])'))
        print(R, S, tag, 'h(G) =', round(float(gp('ellheight(E, G)')), 3), 'h(G)/h(sat_1000) =', round(ratio, 6), round(time.time()-t0), 's', flush=True)
