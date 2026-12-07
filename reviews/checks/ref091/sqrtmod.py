# Written with Claude (an AI model): a program of the separate AI referee REF091, 6 December 2026 (UTC), of the 0.9.1
# candidate; copied by INT31b (release 0.9.1), unchanged below these two lines. Not checked by a person.
# REF091 scratch: does sympy.sqrt_mod (the repository's rank_second.sqrt_mod_p) hang or err on typical inputs?
import random, time, sympy, signal
signal.signal(signal.SIGALRM, lambda *a: (_ for _ in ()).throw(TimeoutError()))
rng = random.Random(1); slow = []
ps = [p for p in sympy.primerange(3, 3000)] + [10207481, 22344401, 5546713, 1519121] + [sympy.nextprime(10**k) for k in (12, 20, 40, 80)]
for p in ps:
    for _ in range(30):
        u = rng.randrange(1, p)
        if sympy.legendre_symbol(u, p) != 1: continue
        signal.alarm(5); t = time.time()
        try:
            r = int(sympy.sqrt_mod(u, p)); ok = (r * r - u) % p == 0
        except TimeoutError: slow.append((p, u, 'TIMEOUT')); continue
        finally: signal.alarm(0)
        if not ok: slow.append((p, u, 'WRONG'))
        elif time.time() - t > 1: slow.append((p, u, round(time.time() - t, 1)))
print('cases with timeout, wrong root or > 1 s:', slow[:10], len(slow))
