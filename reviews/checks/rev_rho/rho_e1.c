// Written with Claude (an AI model) (a separate AI reviewer's program; this line added by the integrator PACKW, the rest unchanged except machine paths replaced by <workspace>/).
// REV_RHO: e = 1 test with the two diagonal labels (rho_1, rho_2) on fibres tau = r + s i.
// Own implementation (rev_pi1 code not read). Build: gcc -O2 -o rho_e1 rho_e1.c
// Input (stdin), one fibre per line:  r s k1 p_1 .. p_k1 k2 q_1 .. q_k2
//   p_i = candidate primes of rho_1, q_i = candidate primes of rho_2 (computed by mkinput.py)
// Usage: rho_e1 LMAX [mode] [dump]
//   mode 0: all odd primes l <= LMAX (l = 5 mod 8: Ge1 only; l = 3 mod 8: rho_1 with pinned roots; l = +-1 mod 8: both)
//   mode 1: only l = 1 mod 8      mode 7: only l = 7 mod 8     mode 17: only l = +-1 mod 8
//   mode 5: Ge1 only (no rho identity at any prime; control: nothing may be excluded for l <= 1000 on census fibres)
//   dump 1: print the reachable set mask per prime (for the cross-check with rho_ref.py)
// Output per fibre: r s ncand verdict(EXCL|SURV|GE1FAIL|TOOMANY) lastprime nsurv [rho1:rho2 ...]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXL 20000
typedef long long ll;

static signed char *QR[MAXL + 1];
static int *SQ[MAXL + 1];
static int IOTA[MAXL + 1];
static int primes[MAXL], np;
static ll n_inconsistent = 0;

static void mktab(int l) {
    QR[l] = malloc(l);
    SQ[l] = malloc(sizeof(int) * l);
    memset(QR[l], -1, l);
    QR[l][0] = 0;
    for (int x = 0; x < l; x++) SQ[l][x] = -1;
    SQ[l][0] = 0;
    for (int x = 1; x < l; x++) {
        int y = (int)((ll)x * x % l);
        QR[l][y] = 1;
        if (SQ[l][y] < 0) SQ[l][y] = x;
    }
    IOTA[l] = (l % 4 == 1) ? SQ[l][l - 1] : -1;
}

// (x + i y)^e in F_l[i]
static void fl2pow(int l, ll x, ll y, int e, ll *ox, ll *oy) {
    ll rx = 1, ry = 0;
    while (e) {
        if (e & 1) {
            ll nx = (rx * x - ry * y) % l, ny = (rx * y + ry * x) % l;
            rx = nx < 0 ? nx + l : nx;
            ry = ny < 0 ? ny + l : ny;
        }
        ll nx = (x * x - y * y) % l, ny = (2 * x * y) % l;
        x = nx < 0 ? nx + l : nx;
        y = ny;
        e >>= 1;
    }
    *ox = rx;
    *oy = ry;
}

// symbol that rho must have, 0 = no condition, 2 = inconsistent
// sY = sign factor for M +- Y, sX = sign factor for M +- X
static int chi(int l, ll M, ll Rj, ll Rk, int sY, int sX) {
    ll inv2 = (l + 1) / 2;
    ll Y = ((Rj - Rk) % l + l) % l * inv2 % l;
    ll X = (Rj + Rk) % l * inv2 % l;
    ll h[4] = {(M + Y) % l, ((M - Y) % l + l) % l, (M + X) % l, ((M - X) % l + l) % l};
    int sg[4] = {sY, sY, sX, sX};
    int res = 0;
    for (int i = 0; i < 4; i++)
        if (h[i]) {
            int q = QR[l][h[i]] * sg[i];
            if (!res) res = q;
            else if (res != q) return 2;
        }
    return res;
}

// reachable set at l: 9-bit mask, bit (c1+1)*3 + (c2+1)
static int local_mask(int l, ll r, ll s, int mode) {
    const signed char *qr = QR[l];
    const int *sq = SQ[l];
    int m8 = l % 8, m4 = l % 4;
    ll rr = r % l, ss = s % l;
    ll s1 = ((rr * rr - ss * ss) % l + l) % l, s2 = 2 * rr * ss % l;
    ll a = (s1 + s2) % l, b = ((s1 - s2) % l + l) % l;
    ll Nt = (rr * rr + ss * ss) % l;
    ll io = IOTA[l];
    int two = qr[2 % l];
    int mask = 0;
    for (int k = 0; k <= l; k++) {
        ll u = (k < l) ? 1 : 0, v = (k < l) ? k : 1;
        ll t1 = ((u * u - v * v) % l + l) % l, t2 = 2 * u * v % l;
        ll A = (t1 + t2) % l, B = ((t1 - t2) % l + l) % l;
        ll M = Nt * ((u * u + v * v) % l) % l;
        ll Zx[4] = {a * t1 % l, b * t1 % l, A * s1 % l, B * s1 % l};
        ll Zy[4] = {b * t2 % l, a * t2 % l, B * s2 % l, A * s2 % l};
        ll F[4];
        int ok = 1;
        for (int j = 0; j < 4; j++) {
            F[j] = (Zx[j] * Zx[j] + Zy[j] * Zy[j]) % l;
            if (qr[F[j]] < 0) { ok = 0; break; }
        }
        if (!ok) continue;
        if (m4 == 1) {
            for (int j = 0; j < 2 && ok; j++) {
                ll z = (Zx[j] + io * Zy[j]) % l, zz = ((Zx[j] - io * Zy[j]) % l + l) % l;
                if (qr[z] < 0 || qr[zz] < 0) ok = 0;
            }
            if (!ok) continue;
        }
        int c1 = 0, c2 = 0;
        if (mode != 5) {
            if (m8 == 1 || m8 == 7) {
                c1 = chi(l, M, sq[F[0]], sq[F[1]], 1, 1);
                c2 = chi(l, M, sq[F[2]], sq[F[3]], 1, 1);
            } else if (m8 == 3) {
                ll R1, R2, y;
                fl2pow(l, Zx[0], Zy[0], (l + 1) / 2, &R1, &y);
                if (y != 0 || (R1 * R1 - F[0]) % l != 0) { fprintf(stderr, "pin error\n"); exit(1); }
                fl2pow(l, Zx[1], Zy[1], (l + 1) / 2, &R2, &y);
                if (y != 0 || (R2 * R2 - F[1]) % l != 0) { fprintf(stderr, "pin error\n"); exit(1); }
                c1 = chi(l, M, R1, R2, 1, two);
                c2 = 0;
            }
        }
        if (c1 == 2 || c2 == 2) { n_inconsistent++; continue; }
        mask |= 1 << ((c1 + 1) * 3 + (c2 + 1));
    }
    return mask;
}

#define MAXC (1 << 24)
static uint32_t *C1, *C2;

int main(int argc, char **argv) {
    int LMAX = argc > 1 ? atoi(argv[1]) : 1000;
    int mode = argc > 2 ? atoi(argv[2]) : 0;
    int dump = argc > 3 ? atoi(argv[3]) : 0;
    if (LMAX > MAXL) LMAX = MAXL;
    char *comp = calloc(LMAX + 1, 1);
    for (int i = 2; i <= LMAX; i++) {
        if (!comp[i]) {
            if (i > 2) { primes[np++] = i; mktab(i); }
            for (ll j = (ll)i * i; j <= LMAX; j += i) comp[j] = 1;
        }
    }
    C1 = malloc(sizeof(uint32_t) * MAXC);
    C2 = malloc(sizeof(uint32_t) * MAXC);
    ll r, s;
    while (scanf("%lld %lld", &r, &s) == 2) {
        int k1, k2;
        ll P1[40], P2[40];
        if (scanf("%d", &k1) != 1) return 1;
        for (int i = 0; i < k1; i++) if (scanf("%lld", &P1[i]) != 1) return 1;
        if (scanf("%d", &k2) != 1) return 1;
        for (int i = 0; i < k2; i++) if (scanf("%lld", &P2[i]) != 1) return 1;
        if (k1 + k2 > 28 || k1 > 20 || k2 > 20) {
            printf("%lld %lld -1 TOOMANY 0 -1\n", r, s);
            continue;
        }
        // common primes: masks of pairs to exclude (rho_1, rho_2 coprime)
        int nc = 0, toomany = 0;
        for (uint32_t m1 = 0; m1 < (1u << k1) && !toomany; m1++) {
            ll bad2 = 0;
            for (int i = 0; i < k1; i++)
                if (m1 >> i & 1)
                    for (int j = 0; j < k2; j++)
                        if (P1[i] == P2[j]) bad2 |= 1u << j;
            for (uint32_t m2 = 0; m2 < (1u << k2); m2++) {
                if (m2 & bad2) continue;
                if (nc >= MAXC) { toomany = 1; break; }
                C1[nc] = m1;
                C2[nc] = m2;
                nc++;
            }
        }
        if (toomany) { printf("%lld %lld -1 TOOMANY 0 -1\n", r, s); continue; }
        int ncand = nc, last = 0, ge1fail = 0;
        if (dump) printf("# %lld %lld\n", r, s);
        for (int ip = 0; ip < np && (nc > 0 || dump); ip++) {
            int l = primes[ip];
            int m8 = l % 8;
            if (mode == 1 && m8 != 1) continue;
            if (mode == 7 && m8 != 7) continue;
            if (mode == 17 && m8 != 1 && m8 != 7) continue;
            int mask = local_mask(l, r, s, mode);
            if (dump) printf("#   l=%d mask=%d\n", l, mask);
            if (mask == 0) { if (!ge1fail) { ge1fail = l; last = l; } nc = 0; if (!dump) break; else continue; }
            // allowed[e1+1][e2+1]
            int allowed[3][3];
            for (int e1 = -1; e1 <= 1; e1++)
                for (int e2 = -1; e2 <= 1; e2++) {
                    int okk = 0;
                    for (int c1 = -1; c1 <= 1; c1++)
                        for (int c2 = -1; c2 <= 1; c2++)
                            if (mask >> ((c1 + 1) * 3 + (c2 + 1)) & 1)
                                if ((c1 == 0 || e1 == 0 || c1 == e1) && (c2 == 0 || e2 == 0 || c2 == e2)) okk = 1;
                    allowed[e1 + 1][e2 + 1] = okk;
                }
            uint32_t neg1 = 0, zero1 = 0, neg2 = 0, zero2 = 0;
            for (int i = 0; i < k1; i++) {
                int q = QR[l][P1[i] % l];
                if (q < 0) neg1 |= 1u << i;
                if (q == 0) zero1 |= 1u << i;
            }
            for (int i = 0; i < k2; i++) {
                int q = QR[l][P2[i] % l];
                if (q < 0) neg2 |= 1u << i;
                if (q == 0) zero2 |= 1u << i;
            }
            int w = 0;
            for (int i = 0; i < nc; i++) {
                int e1 = (C1[i] & zero1) ? 0 : ((__builtin_popcount(C1[i] & neg1) & 1) ? -1 : 1);
                int e2 = (C2[i] & zero2) ? 0 : ((__builtin_popcount(C2[i] & neg2) & 1) ? -1 : 1);
                if (allowed[e1 + 1][e2 + 1]) {
                    C1[w] = C1[i];
                    C2[w] = C2[i];
                    w++;
                }
            }
            if (w < nc) last = l;
            nc = w;
        }
        printf("%lld %lld %d %s %d %d", r, s, ncand, ge1fail ? "GE1FAIL" : (nc == 0 ? "EXCL" : "SURV"), last, nc);
        for (int i = 0; i < nc && i < 64; i++) {
            printf(" ");
            int first = 1;
            if (!C1[i]) printf("1");
            for (int j = 0; j < k1; j++)
                if (C1[i] >> j & 1) { printf(first ? "%lld" : "*%lld", P1[j]); first = 0; }
            printf(":");
            first = 1;
            if (!C2[i]) printf("1");
            for (int j = 0; j < k2; j++)
                if (C2[i] >> j & 1) { printf(first ? "%lld" : "*%lld", P2[j]); first = 0; }
        }
        printf("\n");
        fflush(stdout);
    }
    fprintf(stderr, "inconsistent sigma evaluations (should be 0): %lld\n", n_inconsistent);
    return 0;
}
