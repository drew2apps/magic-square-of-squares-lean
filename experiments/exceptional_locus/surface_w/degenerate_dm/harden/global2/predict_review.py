# Written with Claude (an AI model). Same prediction as predict_skeleton.py for the reviewer's cubic points
# (review_r3c 3a: 2+i, 4+i, 7+4i; regenerated with the same recipe, cubicpts_*.log; first line = the reviewer's
# residual 48t^3 - (48i+7)t^2 + (14i-48)t - (48i+7) on 2+i, checked by eye).
import sys
sys.argv = ['x']
exec(open('predict_skeleton.py').read().split("for (r, s, f) in")[0])
review = {(2, 1): 'c=1: -(8/3) log 5; c=i: +2 log 7', (4, 1): 'c=1: -(8/3) log 17; c=i: 2 log 23 - 2 log 7',
          (7, 4): 'c=1: -(8/3)(log 5 + log 13); c=i: 2 log 89 - 2 log 23'}
for (r, s) in [(2, 1), (4, 1), (7, 4)]:
    res = run(r, s, f'cubicpts_{r}_{s}.log')
    print(f'{r}+{s}i:  review_r3c lindep: {review[(r, s)]}')
    for k, (val, v, det) in res.items():
        print(f'   c={k[0]} p={k[1]} v={v}: predicted avg g_p = {val:.6f} log {k[1]}   (e, f, a, sgn): {det}')
