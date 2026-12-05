# Written by an AI model (g2), not read by a person. Profile one knet8 case.
import sys, time
sys.argv = ['knet8.py', '-1,-1;-1,0;-1,1;0,-1;0,0;1,-1', '32003']
src = open('knet8.py').read()
src = src[:src.index('t0 = time.time(); genera = {}')]
exec(src)
for deltas, sub in (((2, 2, 2), (0, 0, 0)), ((1, 1, 1), (0, 0, 0)), ((1, 2, 2), (0, 0, 0))):
    R, I, S = build(deltas, sub)
    t0 = time.time(); one = I.is_one(); t1 = time.time()
    print(deltas, sub, 'unit' if one else 'nonunit', round(t1 - t0, 1), flush=True)
    if not one:
        print('  dim', I.dimension() - 2, round(time.time() - t1, 1), flush=True)
