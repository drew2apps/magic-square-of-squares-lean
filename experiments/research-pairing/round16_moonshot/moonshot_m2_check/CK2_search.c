/* Written by an AI model, not read by a person.
 *
 * CK2_search.c (hostile review of Theorem M2-U, item 4): direct search for rational t = u/v > 0 at which the three
 * forms F0 = m^2 v^2 + n^2 u^2, F8 = n^2 v^2 + m^2 u^2, F4 = S (u^2 + v^2)/2 are rational squares.
 * Compiled and driven by CK2_search.py (gcc -O2, needs __int128).
 *
 *   mode "list H":   prints the complete lists, by brute force over 0 <= u, v <= H, gcd(u, v) = 1:
 *                    "A u v" when u^2 + v^2 = 2 w^2, "B u v" when u^2 + v^2 = w^2.
 *   mode "param H":  the same lists from the parametrisation of Pythagorean triples (primitive legs (a, b):
 *                    B: (u, v) = (a, b), (b, a); A: (u, v) = (a + b, |a - b|) and swapped), max(u, v) <= H.
 *   mode "scan H":   reads lines "typ m n" (typ = 1: S = k^2, uses list A; typ = 2: S = 2 k^2, uses list B) from
 *                    stdin and prints "hit typ m n u v" for every (u, v) of the parametrised list with F0 and F8
 *                    squares (F4 is a square on the list by construction).  Exact test in 128-bit integers.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned __int128 u128;
typedef long long ll;

static ll gcdll(ll a, ll b) { while (b) { ll t = a % b; a = b; b = t; } return a < 0 ? -a : a; }

static int issq128(u128 x) {
    long double r = sqrtl((long double)x);
    u128 s = (u128)r;
    while (s * s > x) s--;
    while ((s + 1) * (s + 1) <= x) s++;
    return s * s == x;
}
static int issq64(unsigned long long x) {
    unsigned long long s = (unsigned long long)sqrtl((long double)x);
    while (s * s > x) s--;
    while ((s + 1) * (s + 1) <= x) s++;
    return s * s == x;
}

static ll *LA, *LB; static long nA, nB, capA, capB;
static void pushA(ll u, ll v) { if (nA + 1 > capA) { capA = capA ? 2 * capA : 1 << 16; LA = realloc(LA, 2 * capA * sizeof(ll)); } LA[2 * nA] = u; LA[2 * nA + 1] = v; nA++; }
static void pushB(ll u, ll v) { if (nB + 1 > capB) { capB = capB ? 2 * capB : 1 << 16; LB = realloc(LB, 2 * capB * sizeof(ll)); } LB[2 * nB] = u; LB[2 * nB + 1] = v; nB++; }

static void build(ll H) {
    /* the degenerate members first: (1, 1) on A; (0, 1), (1, 0) on B */
    pushA(1, 1); pushB(0, 1); pushB(1, 0);
    for (ll p = 2; p * p <= 4 * H + 4; p++)
        for (ll q = 1; q < p; q++) {
            if (((p - q) & 1) == 0 || gcdll(p, q) != 1) continue;
            ll a = p * p - q * q, b = 2 * p * q;
            if (a <= H && b <= H) { pushB(a, b); pushB(b, a); }
            ll u = a + b, v = a > b ? a - b : b - a;
            if (u <= H) { pushA(u, v); pushA(v, u); }
        }
}

int main(int argc, char **argv) {
    if (argc < 3) return 1;
    ll H = atoll(argv[2]);
    if (!strcmp(argv[1], "list")) {
        for (ll u = 0; u <= H; u++)
            for (ll v = 0; v <= H; v++) {
                if (gcdll(u, v) != 1) continue;
                unsigned long long q = (unsigned long long)(u * u + v * v);
                if (issq64(q)) printf("B %lld %lld\n", u, v);
                if ((q & 1) == 0 && issq64(q / 2)) printf("A %lld %lld\n", u, v);
            }
        return 0;
    }
    build(H);
    if (!strcmp(argv[1], "param")) {
        for (long i = 0; i < nA; i++) printf("A %lld %lld\n", LA[2 * i], LA[2 * i + 1]);
        for (long i = 0; i < nB; i++) printf("B %lld %lld\n", LB[2 * i], LB[2 * i + 1]);
        return 0;
    }
    /* scan */
    char sq64[64]; memset(sq64, 0, 64); for (int i = 0; i < 64; i++) sq64[(i * i) & 63] = 1;
    char sq63[63]; memset(sq63, 0, 63); for (int i = 0; i < 63; i++) sq63[(i * i) % 63] = 1;
    int typ; ll m, n; long tested = 0;
    while (scanf("%d %lld %lld", &typ, &m, &n) == 3) {
        ll *L = typ == 1 ? LA : LB; long N = typ == 1 ? nA : nB;
        u128 m2 = (u128)m * m, n2 = (u128)n * n;
        unsigned mm = (unsigned)((m * m) & 63), nn = (unsigned)((n * n) & 63);
        unsigned m63 = (unsigned)((m % 63) * (m % 63) % 63), n63 = (unsigned)((n % 63) * (n % 63) % 63);
        for (long i = 0; i < N; i++) {
            ll u = L[2 * i], v = L[2 * i + 1];
            unsigned uu = (unsigned)((u * u) & 63), vv = (unsigned)((v * v) & 63);
            if (!sq64[(mm * vv + nn * uu) & 63] || !sq64[(nn * vv + mm * uu) & 63]) continue;
            unsigned u63 = (unsigned)((u % 63) * (u % 63) % 63), v63 = (unsigned)((v % 63) * (v % 63) % 63);
            if (!sq63[(m63 * v63 + n63 * u63) % 63] || !sq63[(n63 * v63 + m63 * u63) % 63]) continue;
            u128 u2 = (u128)u * u, v2 = (u128)v * v;
            if (!issq128(m2 * v2 + n2 * u2)) continue;
            if (!issq128(n2 * v2 + m2 * u2)) continue;
            printf("hit %d %lld %lld %lld %lld\n", typ, m, n, u, v);
        }
        tested += N;
    }
    printf("tested %ld\n", tested);
    return 0;
}
