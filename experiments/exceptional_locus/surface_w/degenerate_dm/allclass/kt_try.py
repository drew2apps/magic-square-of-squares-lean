# Written with Claude (an AI model). Quick timing test of killtest.gp on 2+i (one cubic point, d = ab = -7).
import cypari2, time
pari = cypari2.Pari(); pari.allocatemem(1500*10**6); pari('default(realprecision,60)')
pari('read("killtest.gp")')
t=time.time(); P = pari('P=hpoints(2,1)'); print('npoints', len(P), time.time()-t, flush=True)
for k in range(min(3,len(P))): print(P[k][0], '|', P[k][1], P[k][2], P[k][3])
t=time.time(); v = pari('psid(2,1,-7,P[1][1],P[1][2])'); print([float(z) if k<2 else z for k,z in enumerate(v)], time.time()-t, flush=True)
t=time.time(); v = pari('psid(2,1,7,P[1][1],P[1][2])'); print([float(z) if k<2 else z for k,z in enumerate(v)], time.time()-t, flush=True)
t=time.time(); v = pari('psid(2,1,13,P[1][1],P[1][2])'); print([float(z) if k<2 else z for k,z in enumerate(v)], time.time()-t, flush=True)
