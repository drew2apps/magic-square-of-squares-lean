/* L7 (round 16): seven squares, two primes, the open supports of Theorem S2 for k + l <= 4.
   Written by an AI model; not read by a person. Experiment (tier D), not counted; nothing here changes the census.

   Theorem S2 (experiments/research-pairing/sunit_r2/SUNIT_R2.md; written proofs, reviewed by z27 and z28), e = p^k q^l,
   p != q primes = 1 (mod 4), q = N(sigma), p = N(pi), g = k - alpha, h = l - |beta|:
     (2a)  p^(2g) | Re or Im of sigma^(4l),  q^(2h) | Re or Im of pi^(4k);
     (2b)  p^(2g) | Re or Im of sigma^(2u), u = l - beta_b in [1, 2l - 1], g >= 1;  q^(2h) | Re or Im of pi^(2u'),
           u' <= 2k - 1, h >= 1;
     and p < 2 q^l, q < 2 p^k.
   For sigma = c + d i the real and imaginary parts of sigma^2, sigma^4, sigma^6, sigma^8 are products of these ten
   factors (a = c^2 - d^2, b = 2cd, A = a^2 - b^2, B = 2ab):
     j = 0..3: c, d, c - d, c + d                (sigma^2: Re = (c - d)(c + d), Im = 2cd)
     j = 4, 5: c^2 - 2cd - d^2, c^2 + 2cd - d^2  (sigma^4: Re = F4 F5, Im = 4 F0 F1 F2 F3)
     j = 6, 7: a^2 - 3b^2, 3a^2 - b^2           (sigma^6: Re = a F6, Im = b F7)
     j = 8, 9: A - B, A + B                      (sigma^8: Re = F8 F9, Im = 2AB)
   Within one power the factors are pairwise coprime away from 2 and 3, so for an odd prime t != 3, t^2 dividing Re or
   Im of the power means t^2 divides one factor.
   This program, for every prime r = 1 (mod 4) with R0 <= r < R1, writes r = c^2 + d^2 (c > d > 0) and prints
   "C t r j" for every prime t = 1 (mod 4), t != r, with t^2 | F_j and 2 t^3 > r (from q < 2p^k with k <= 3), over
   j = 0..5 (DEG = 2: sigma^2, sigma^4) or j = 0..9 (DEG = 4: up to sigma^8). Each factor is divided by every prime up to
   the cube root of what is left; the rest is 1, a prime, a product of two primes or the square of a prime, and the last
   is found by an exact integer square root. Every candidate is then decided in exact integers by l7_check.py.
   Mode plant (positive control): the same, with two extra factors per r, t1^2 * c and t2^2, where t1 is the least and
   t2 the greatest prime = 1 (mod 4), t != r, with 2 t^3 > r and t^2 <= 2r; their candidates are printed as "P t r j".
   usage: l7_find find|plant DEG R0 R1   (stdout; SUMMARY at the end) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
typedef unsigned long long u64; typedef unsigned __int128 u128; typedef long long ll;

static u64 mulmod(u64 a, u64 b, u64 m) { return (u64)((u128)a * b % m); }
static u64 powmod(u64 a, u64 e, u64 m) { u64 r = 1; a %= m; while (e) { if (e & 1) r = mulmod(r, a, m); a = mulmod(a, a, m); e >>= 1; } return r; }
static int isprime(u64 n) {
    if (n < 2) return 0;
    static const u64 sp[] = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37};
    for (int i = 0; i < 12; i++) { if (n % sp[i] == 0) return n == sp[i]; }
    u64 d = n - 1; int s = 0; while (!(d & 1)) { d >>= 1; s++; }
    for (int i = 0; i < 12; i++) {
        u64 x = powmod(sp[i], d, n);
        if (x == 1 || x == n - 1) continue;
        int ok = 0; for (int r = 1; r < s; r++) { x = mulmod(x, x, n); if (x == n - 1) { ok = 1; break; } }
        if (!ok) return 0;
    }
    return 1;
}
static u64 isqrt_u(u64 n) { u64 s = (u64)sqrtl((long double)n); while (s * s > n) s--; while ((s + 1) * (s + 1) <= n) s++; return s; }
static int twosq(u64 q, ll *c, ll *d) {          /* q = c^2 + d^2, c > d > 0 (Cornacchia) */
    u64 t = 0;
    for (u64 a = 2; ; a++) { u64 x = powmod(a, (q - 1) / 4, q); if (mulmod(x, x, q) == q - 1) { t = x; break; } }
    u64 a = q, b = t, lim = isqrt_u(q);
    while (b > lim) { u64 r = a % b; a = b; b = r; }
    u64 rest = q - b * b, e = isqrt_u(rest);
    if (e * e != rest) return 0;
    *c = (ll)(b > e ? b : e); *d = (ll)(b > e ? e : b); return 1;
}

static u64 *PR; static ll npr;                    /* all primes up to the cube-root bound */
static ll ncand, nfac;

static void report(char tag, u64 t, u64 r, int j) {
    if (t % 4 != 1 || t == r || (u128)2 * t * t * t <= r) return;
    ncand++; printf("%c %llu %llu %d\n", tag, t, r, j);
}
static void scan(u64 f, u64 r, int j, char tag) {
    if (f == 0) return;
    nfac++;
    for (ll i = 0; i < npr; i++) {
        u64 t = PR[i];
        if ((u128)t * t * t > f) break;
        if (f % t) continue;
        int e = 0; while (f % t == 0) { f /= t; e++; }
        if (e >= 2) report(tag, t, r, j);
    }
    if (f > 1) { u64 s = isqrt_u(f); if (s * s == f) report(tag, s, r, j); }
}
static u64 uabs(ll x) { return (u64)(x < 0 ? -x : x); }

int main(int argc, char **argv) {
    if (argc != 5) { fprintf(stderr, "usage: l7_find find|plant DEG R0 R1\n"); return 1; }
    int plant = !strcmp(argv[1], "plant"); int DEG = atoi(argv[2]);
    if ((!plant && strcmp(argv[1], "find")) || (DEG != 2 && DEG != 4)) { fprintf(stderr, "bad mode or DEG\n"); return 1; }
    u64 R0 = strtoull(argv[3], 0, 10), R1 = strtoull(argv[4], 0, 10);
    if (R1 > (DEG == 2 ? 4000000000000ULL : 1000000000ULL)) { fprintf(stderr, "R1 too large for exact 64-bit factors\n"); return 1; }
    long double fmax = DEG == 2 ? 2.0L * R1 : 3.0L * (long double)R1 * R1;
    u64 PM = (u64)cbrtl(fmax) + 10; if (plant) { u64 s = isqrt_u(2 * R1) + 10; if (s > PM) PM = s; }
    char *comp = calloc(PM + 1, 1); PR = malloc(sizeof(u64) * (PM / 2 + 10));
    for (u64 i = 2; i <= PM; i++) { if (comp[i]) continue; PR[npr++] = i; for (u64 j = i * i; j <= PM; j += i) comp[j] = 1; }
    ll nr = 0, nplant = 0;
    printf("# l7_find %s %d %llu %llu. Written by an AI model; not read by a person.\n", argv[1], DEG, R0, R1);
    for (u64 r = R0 + ((5 - R0 % 4) % 4); r < R1; r += 4) {
        if (!isprime(r)) continue;
        ll c, d; if (!twosq(r, &c, &d)) { fprintf(stderr, "twosq failed at %llu\n", r); return 2; }
        nr++;
        ll a = c * c - d * d, b = 2 * c * d;
        ll F[10] = {c, d, c - d, c + d, c * c - 2 * c * d - d * d, c * c + 2 * c * d - d * d, 0, 0, 0, 0};
        if (DEG == 4) { ll A = a * a - b * b, B = 2 * a * b; F[6] = a * a - 3 * b * b; F[7] = 3 * a * a - b * b; F[8] = A - B; F[9] = A + B; }
        int nf = DEG == 2 ? 6 : 10;
        for (int j = 0; j < nf; j++) scan(uabs(F[j]), r, j, 'C');
        if (plant) {
            u64 t1 = 0, t2 = 0, top = isqrt_u(2 * r);
            for (ll i = 0; i < npr && PR[i] <= top; i++) {
                u64 t = PR[i];
                if (t % 4 != 1 || t == r || (u128)2 * t * t * t <= r) continue;
                if (!t1) t1 = t;
                t2 = t;
            }
            if (t1) { nplant += 2; scan(t1 * t1 * (u64)c, r, 10, 'P'); scan(t2 * t2, r, 11, 'P'); }
        }
    }
    printf("SUMMARY mode=%s DEG=%d R0=%llu R1=%llu primes_r=%lld factors=%lld candidates=%lld planted=%lld\n",
           argv[1], DEG, R0, R1, nr, nfac, ncand, nplant);
    return 0;
}
