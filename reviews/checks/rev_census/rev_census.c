/* rev_census.c -- reviewer's own check of the Ge1_l census.
 * Written with Claude (an AI model), from the prose definitions only.
 *
 * tau = r + s i, s1 = r^2 - s^2, s2 = 2rs, a = s1 + s2, b = s1 - s2.
 * sigma = (u:v): t1 = u^2 - v^2, t2 = 2uv, A = t1 + t2, B = t1 - t2.
 * Z1 = a t1 + i b t2, Z2 = b t1 + i a t2, Z3 = A s1 + i B s2, Z4 = B s1 + i A s2.
 * Ge1_l(r:s) true iff some sigma in P^1(F_l) has
 *   both components of Z1 square-or-0, both components of Z2 square-or-0,
 *   N(Z3) square-or-0, N(Z4) square-or-0   (mod l).
 *
 * modes:
 *   tables LMAX [mut]            print share of true classes for each l = 1 mod 4, l <= LMAX
 *   dump   LMAX [mut]            print full tables (one line per l) for cross-checks
 *   sieve  LO HI LMAX [mut]      wheel sieve over LO < r <= HI, all 0 < s < r, gcd 1, r - s odd
 *   plain  LO HI LMAX [mut]      plain double loop (no wheel), same output
 *   check  FILE LMAX [mut]       direct sigma search (no tables) for every "r s" in FILE
 * mut: 0 none, 1 drop Z1, 2 drop Z2, 3 drop N(Z3), 4 drop N(Z4)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef unsigned long long u64;
typedef unsigned int u32;
typedef long long i64;

static int is_prime(int n) {
    if (n < 2) return 0;
    for (int d = 2; (i64)d * d <= n; d++) if (n % d == 0) return 0;
    return 1;
}
static i64 powmod(i64 b, i64 e, i64 m) {
    i64 x = 1; b %= m;
    while (e) { if (e & 1) x = x * b % m; b = b * b % m; e >>= 1; }
    return x;
}
static int find_iota(int l) {
    for (int x = 2; x < l; x++) {
        i64 y = powmod(x, (l - 1) / 4, l);
        if (y * y % l == l - 1) return (int)y;
    }
    fprintf(stderr, "no iota for %d\n", l); exit(1);
}
static inline i64 md(i64 x, i64 l) { x %= l; if (x < 0) x += l; return x; }

/* direct test of one class (r:s) mod l by plain enumeration of all l+1 sigma.
   sq[x] = 1 iff x is a square or 0 mod l. */
static int ge1_direct(int l, int iota, const unsigned char *sq, i64 r, i64 s, int mut) {
    i64 s1 = md(r * r - s * s, l), s2 = md(2 * r * s, l);
    i64 a = md(s1 + s2, l), b = md(s1 - s2, l);
    for (int k = 0; k <= l; k++) {
        i64 u = (k < l) ? k : 1, v = (k < l) ? 1 : 0;
        i64 t1 = md(u * u - v * v, l), t2 = md(2 * u * v, l);
        i64 A = md(t1 + t2, l), B = md(t1 - t2, l);
        i64 x, y;
        if (mut != 1) {
            x = a * t1 % l; y = b * t2 % l;
            if (!sq[md(x + iota * y, l)]) continue;
            if (!sq[md(x - iota * y, l)]) continue;
        }
        if (mut != 2) {
            x = b * t1 % l; y = a * t2 % l;
            if (!sq[md(x + iota * y, l)]) continue;
            if (!sq[md(x - iota * y, l)]) continue;
        }
        if (mut != 3) {
            x = A * s1 % l; y = B * s2 % l;
            if (!sq[(x * x + y * y) % l]) continue;
        }
        if (mut != 4) {
            x = B * s1 % l; y = A * s2 % l;
            if (!sq[(x * x + y * y) % l]) continue;
        }
        return 1;
    }
    return 0;
}

static unsigned char *make_sq(int l) {
    unsigned char *sq = calloc(l, 1);
    for (i64 x = 0; x < l; x++) sq[x * x % l] = 1;
    return sq;
}

/* g[c], c = 0..l-1: class (c:1), i.e. r/s = c; g[l]: class (1:0), i.e. s = 0 */
static unsigned char *build_g(int l, int mut) {
    int iota = find_iota(l);
    unsigned char *sq = make_sq(l);
    unsigned char *g = malloc(l + 1);
    for (int c = 0; c <= l; c++)
        g[c] = (unsigned char)ge1_direct(l, iota, sq, (c < l) ? c : 1, (c < l) ? 1 : 0, mut);
    free(sq);
    return g;
}

#define MAXP 4096
static int NP, P[MAXP];
static unsigned char *G[MAXP];
static unsigned char *T[MAXP];   /* T[j][rl*l + sl] */
static double share[MAXP];

static void load_primes(int LMAX, int mut, int need_T) {
    NP = 0;
    for (int l = 5; l <= LMAX; l += 4) if (is_prime(l)) {
        if (NP >= MAXP) { fprintf(stderr, "too many primes\n"); exit(1); }
        P[NP] = l;
        G[NP] = build_g(l, mut);
        int cnt = 0; for (int c = 0; c <= l; c++) cnt += G[NP][c];
        share[NP] = (double)cnt / (l + 1);
        if (need_T) {
            unsigned char *t = calloc((size_t)l * l, 1);
            int *inv = malloc(sizeof(int) * l);
            inv[0] = 0;
            for (int x = 1; x < l; x++) inv[x] = (int)powmod(x, l - 2, l);
            for (int rl = 0; rl < l; rl++) for (int sl = 0; sl < l; sl++) {
                unsigned char val;
                if (sl == 0) val = (rl == 0) ? 0 : G[NP][l];
                else val = G[NP][(i64)rl * inv[sl] % l];
                t[(size_t)rl * l + sl] = val;
            }
            free(inv);
            T[NP] = t;
        }
        NP++;
    }
}

static u64 gcd64(u64 a, u64 b) { while (b) { u64 t = a % b; a = b; b = t; } return a; }

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage\n"); return 1; }
    const char *mode = argv[1];

    if (!strcmp(mode, "tables") || !strcmp(mode, "dump")) {
        int LMAX = atoi(argv[2]); int mut = argc > 3 ? atoi(argv[3]) : 0;
        load_primes(LMAX, mut, 0);
        for (int j = 0; j < NP; j++) {
            int l = P[j], cnt = 0;
            for (int c = 0; c <= l; c++) cnt += G[j][c];
            if (!strcmp(mode, "dump")) {
                printf("%d ", l);
                for (int c = 0; c <= l; c++) putchar('0' + G[j][c]);
                putchar('\n');
            } else {
                printf("%d %d %d %d %d %.6f\n", l, l % 8, cnt, l + 1, G[j][0] + 2 * G[j][l], share[j]);
            }
        }
        return 0;
    }

    if (!strcmp(mode, "check")) {
        const char *fn = argv[2]; int LMAX = atoi(argv[3]); int mut = argc > 4 ? atoi(argv[4]) : 0;
        FILE *f = fopen(fn, "r"); if (!f) { perror(fn); return 1; }
        static u64 R[100000], S[100000]; int n = 0;
        char line[4096];
        while (fgets(line, sizeof line, f)) {
            u64 r, s;
            if (sscanf(line, "%llu %llu", &r, &s) == 2) { R[n] = r; S[n] = s; n++; }
        }
        fclose(f);
        int *nfail = calloc(n, sizeof(int)); int *firstfail = calloc(n, sizeof(int));
        int np = 0;
        for (int l = 5; l <= LMAX; l += 4) if (is_prime(l)) {
            np++;
            int iota = find_iota(l);
            unsigned char *sq = make_sq(l);
            for (int k = 0; k < n; k++) {
                if (!ge1_direct(l, iota, sq, R[k] % l, S[k] % l, mut)) {
                    if (!nfail[k]) firstfail[k] = l;
                    nfail[k]++;
                }
            }
            free(sq);
        }
        int bad = 0;
        for (int k = 0; k < n; k++) {
            int cond = (R[k] > S[k] && S[k] > 0 && gcd64(R[k], S[k]) == 1 && ((R[k] - S[k]) & 1));
            printf("%llu %llu %s cond=%d nfail=%d firstfail=%d\n", R[k], S[k],
                   nfail[k] ? "FAIL" : "PASS", cond, nfail[k], firstfail[k]);
            if (nfail[k] || !cond) bad++;
        }
        fprintf(stderr, "check: %d fibres, %d primes l=1 mod 4 up to %d, %d bad\n", n, np, LMAX, bad);
        return 0;
    }

    if (!strcmp(mode, "sieve") || !strcmp(mode, "plain")) {
        if (argc < 5) { fprintf(stderr, "usage\n"); return 1; }
        u64 LO = strtoull(argv[2], 0, 10), HI = strtoull(argv[3], 0, 10);
        int LMAX = atoi(argv[4]); int mut = argc > 5 ? atoi(argv[5]) : 0;
        load_primes(LMAX, mut, 1);

        /* test order: ascending share (most selective first) */
        int *ord = malloc(sizeof(int) * NP);
        for (int j = 0; j < NP; j++) ord[j] = j;
        for (int i = 1; i < NP; i++) {
            int x = ord[i], k = i - 1;
            while (k >= 0 && share[ord[k]] > share[x]) { ord[k + 1] = ord[k]; k--; }
            ord[k + 1] = x;
        }
        u64 *Mg = malloc(sizeof(u64) * NP);
        for (int j = 0; j < NP; j++) Mg[j] = (~0ULL) / (u64)P[j] + 1;

        u64 nsurv = 0, ncand = 0, nfib = 0;

        if (!strcmp(mode, "plain")) {
            const unsigned char **row = malloc(sizeof(*row) * NP);
            for (u64 r = LO + 1; r <= HI; r++) {
                for (int i = 0; i < NP; i++) { int j = ord[i]; row[i] = T[j] + (size_t)(r % P[j]) * P[j]; }
                /* r - s odd: s has opposite parity to r */
                for (u64 s = (r & 1) ? 2 : 1; s < r; s += 2) {
                    ncand++;
                    int ok = 1;
                    for (int i = 0; i < NP; i++) {
                        int j = ord[i];
                        u32 sl = (u32)(((__uint128_t)(Mg[j] * s) * (u64)P[j]) >> 64);
                        if (!row[i][sl]) { ok = 0; break; }
                    }
                    if (ok && gcd64(r, s) == 1) { printf("%llu %llu\n", r, s); nsurv++; }
                }
            }
            fprintf(stderr, "plain: LO=%llu HI=%llu LMAX=%d mut=%d primes=%d tested=%llu survivors=%llu\n",
                    LO, HI, LMAX, mut, NP, ncand, nsurv);
            return 0;
        }

        /* wheel: pick primes greedily by selectivity per log(l), modulus cap */
        u64 WCAP = 2500000ULL;
        if (getenv("WCAP")) WCAP = strtoull(getenv("WCAP"), 0, 10);
        int inwheel[MAXP]; memset(inwheel, 0, sizeof inwheel);
        int wj[32], nw = 0; u64 W = 1;
        {
            /* consider only small primes */
            for (;;) {
                int best = -1; double bestv = 0;
                for (int j = 0; j < NP; j++) {
                    if (inwheel[j]) continue;
                    if (W * (u64)P[j] > WCAP) continue;
                    if (share[j] <= 0) { best = j; bestv = 1e9; break; }
                    double v = -__builtin_log(share[j]) / __builtin_log((double)P[j]);
                    if (v > bestv) { bestv = v; best = j; }
                }
                if (best < 0 || bestv <= 0) break;
                inwheel[best] = 1; wj[nw++] = best; W *= (u64)P[best];
            }
        }
        fprintf(stderr, "wheel primes:");
        for (int i = 0; i < nw; i++) fprintf(stderr, " %d", P[wj[i]]);
        fprintf(stderr, "  W=%llu\n", W);
        if ((W & 1) == 0) { fprintf(stderr, "W even?\n"); return 1; }
        u64 E[32];
        for (int i = 0; i < nw; i++) {
            u64 q = (u64)P[wj[i]], m = W / q;
            u64 minv = (u64)powmod((i64)(m % q), (i64)q - 2, (i64)q);
            E[i] = (m * minv) % W;        /* = 1 mod q, 0 mod other wheel primes */
        }
        int ntest = 0; int tj[MAXP];
        for (int i = 0; i < NP; i++) if (!inwheel[ord[i]]) tj[ntest++] = ord[i];
        const unsigned char **row = malloc(sizeof(*row) * (ntest + 1));
        u64 *tM = malloc(sizeof(u64) * (ntest + 1)); u64 *tP = malloc(sizeof(u64) * (ntest + 1));
        for (int i = 0; i < ntest; i++) { tM[i] = Mg[tj[i]]; tP[i] = (u64)P[tj[i]]; }

        size_t cap = 1 << 16;
        u32 *La = malloc(sizeof(u32) * cap), *Lb = malloc(sizeof(u32) * cap);

        for (u64 r = LO + 1; r <= HI; r++) {
            size_t n = 1; La[0] = 0; int dead = 0;
            for (int i = 0; i < nw && !dead; i++) {
                int j = wj[i]; int q = P[j];
                const unsigned char *rw = T[j] + (size_t)(r % q) * q;
                int na = 0; int al[1024];
                for (int sl = 0; sl < q; sl++) if (rw[sl]) al[na++] = sl;
                if (!na) { dead = 1; break; }
                while (n * (size_t)na > cap) {
                    cap *= 2;
                    La = realloc(La, sizeof(u32) * cap); Lb = realloc(Lb, sizeof(u32) * cap);
                }
                size_t m = 0;
                for (int k = 0; k < na; k++) {
                    u64 add = ((u64)al[k] * E[i]) % W;
                    for (size_t t = 0; t < n; t++) {
                        u64 x = La[t] + add; if (x >= W) x -= W;
                        Lb[m++] = (u32)x;
                    }
                }
                u32 *tmp = La; La = Lb; Lb = tmp; n = m;
            }
            if (dead) continue;
            for (int i = 0; i < ntest; i++) row[i] = T[tj[i]] + (size_t)(r % tP[i]) * tP[i];
            nfib += n;
            for (size_t t = 0; t < n; t++) {
                u64 s = La[t];
                if (s == 0) s = W;
                if (((s ^ r) & 1) == 0) s += W;      /* need r - s odd; W is odd */
                for (; s < r; s += 2 * W) {
                    ncand++;
                    int ok = 1;
                    for (int i = 0; i < ntest; i++) {
                        u32 sl = (u32)(((__uint128_t)(tM[i] * s) * tP[i]) >> 64);
                        if (!row[i][sl]) { ok = 0; break; }
                    }
                    if (ok && gcd64(r, s) == 1) { printf("%llu %llu\n", r, s); nsurv++; }
                }
            }
        }
        fflush(stdout);
        fprintf(stderr, "sieve: LO=%llu HI=%llu LMAX=%d mut=%d primes=%d wheelres=%llu tested=%llu survivors=%llu\n",
                LO, HI, LMAX, mut, NP, nfib, ncand, nsurv);
        return 0;
    }
    fprintf(stderr, "unknown mode\n");
    return 1;
}
