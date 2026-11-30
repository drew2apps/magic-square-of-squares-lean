/* Written by an AI model, not read by a person.

   lg_sieve.c: lattice sieve for LG.md section 11.  Enumerates every integer pair (m, n) with X0 < m <= X1, 0 < n < m,
   n odd, lying in one of the wheel classes of the configuration (linear conditions c1 m + c2 n = 0 modulo each slot
   modulus; the product of the moduli is W), and tests the remaining table primes with early exit.  One lattice per
   combination of classes (CRT), Lagrange-reduced basis, rows clipped exactly to the region; exact integer arithmetic
   (64-bit, 128-bit for products).  The first two test primes are followed incrementally along a row.
   Output file: one line "m n 1 square(0/1)" for every coprime point that passes every test prime (points with
   gcd(m, n) > 1 that pass are only counted)
   (square = 1 when m^2 + n^2 is a perfect square; m is even and n odd, so it is never twice a square).
   Log file: a checkpoint line every LOGSTEP lattices and a final line with the counters.

   compile:  gcc -O2 -o lg_sieve lg_sieve.c -lm
   run:      ./lg_sieve config X0 X1 outfile logfile [first_lattice [last_lattice_exclusive]]
*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef long long i64; typedef unsigned long long u64; typedef __int128 i128;
#define MAXS 16
#define MAXT 256
#define LOGSTEP 100000
static int ns, nt, nc[MAXS], tp[MAXT];
static i64 q[MAXS], *c1[MAXS], *c2[MAXS], e[MAXS], W, X0, X1;
static unsigned char *t2d[MAXT];
static u64 cnt_lat, cnt_rows, cnt_pts, cnt_stage[MAXT + 1], cnt_out, cnt_noncoprime, leaf, leaf_first, leaf_last;
static FILE *fout, *flog;

static i64 gcd64(i64 a, i64 b) { if (a < 0) a = -a; if (b < 0) b = -b; while (b) { i64 t = a % b; a = b; b = t; } return a; }
static i64 mulmod(i64 a, i64 b, i64 m) { return (i64)(((i128)a * b) % m); }
static i64 invmod(i64 a, i64 m) { /* a invertible modulo m, m > 1 */
    i64 r0 = m, r1 = ((a % m) + m) % m, s0 = 0, s1 = 1;
    while (r1) { i64 k = r0 / r1, t = r0 - k * r1; r0 = r1; r1 = t; t = s0 - k * s1; s0 = s1; s1 = t; }
    if (r0 != 1) { fprintf(stderr, "invmod: not invertible\n"); exit(2); }
    return ((s0 % m) + m) % m;
}
static i64 fdiv(i64 a, i64 b) { i64 k = a / b; if ((a % b != 0) && ((a < 0) != (b < 0))) k--; return k; }
static i64 cdiv(i64 a, i64 b) { return -fdiv(-a, b); }

static void slow(i64 m, i64 n) {
    unsigned um = (unsigned)m, un = (unsigned)n; int i;
    for (i = 2; i < nt; i++) {
        unsigned p = (unsigned)tp[i];
        if (!t2d[i][(um % p) * p + (un % p)]) return;
        cnt_stage[i]++;
    }
    { u64 c = (u64)m * (u64)m + (u64)n * (u64)n; u64 r = (u64)sqrtl((long double)c);
      if (gcd64(m, n) != 1) { cnt_noncoprime++; return; }
      while (r * r > c) r--;
      while ((r + 1) * (r + 1) <= c) r++;
      fprintf(fout, "%lld %lld %d %d\n", m, n, 1, r * r == c); fflush(fout); cnt_out++; }
}

static void lattice(i64 C1, i64 C2) {
    /* kernel of (m, n) -> C1 m + C2 n mod W: basis (W/d, 0), (x, d), d = gcd(C1, W) */
    i64 d = gcd64(C1, W), Wd = W / d, x = 0, x1, y1, x2, y2;
    if (Wd > 1) x = (Wd - mulmod(C2 % Wd, invmod((C1 / d) % Wd, Wd), Wd)) % Wd;
    x1 = Wd; y1 = 0; x2 = x; y2 = d;
    for (;;) {                                                   /* Lagrange reduction */
        i128 n1 = (i128)x1 * x1 + (i128)y1 * y1, n2 = (i128)x2 * x2 + (i128)y2 * y2, dot, num, den; i64 mu, t;
        if (n2 < n1) { t = x1; x1 = x2; x2 = t; t = y1; y1 = y2; y2 = t; n1 = n2; }
        dot = (i128)x1 * x2 + (i128)y1 * y2; num = 2 * dot + n1; den = 2 * n1;
        mu = (i64)(num / den); if ((num % den != 0) && (num < 0)) mu--;
        if (mu == 0) break;
        x2 -= mu * x1; y2 -= mu * y1;
    }
    {
        i128 D128 = (i128)x2 * y1 - (i128)y2 * x1; i64 D = (i64)D128, bmin, bmax, b; int k;
        i64 vx[4], vy[4]; int s = 1;
        if (D < 0) { D = -D; s = -1; }
        vx[0] = X0; vy[0] = 0; vx[1] = X0; vy[1] = X0; vx[2] = X1; vy[2] = 0; vx[3] = X1; vy[3] = X1;
        bmin = 0; bmax = 0;
        for (k = 0; k < 4; k++) {
            i128 num = ((i128)vx[k] * y1 - (i128)vy[k] * x1) * s; i64 lo, hi;
            lo = (i64)(num / D); if ((num % D != 0) && (num < 0)) lo--; hi = lo + ((num % D != 0) ? 1 : 0);
            if (k == 0 || lo < bmin) bmin = lo;
            if (k == 0 || hi > bmax) bmax = hi;
        }
        {
            int q1 = tp[0], q2 = tp[1]; const unsigned char *T1 = t2d[0], *T2 = t2d[1];
            int odd1 = (int)(y1 & 1);
            for (b = bmin; b <= bmax; b++) {
                i64 Px = b * x2, Py = b * y2, lo = -((i64)1 << 62), hi = ((i64)1 << 62), cc[4], dd[4], step, K, m0, n0, sx, sy;
                int r1m, r1n, r2m, r2n, s1m, s1n, s2m, s2n, empty = 0;
                cc[0] = y1; dd[0] = 1 - Py;                       /* n >= 1 */
                cc[1] = x1 - y1; dd[1] = 1 - (Px - Py);           /* m - n >= 1 */
                cc[2] = -x1; dd[2] = Px - X1;                     /* m <= X1 */
                cc[3] = x1; dd[3] = X0 + 1 - Px;                  /* m >= X0 + 1 */
                for (k = 0; k < 4; k++) {
                    if (cc[k] > 0) { i64 t = cdiv(dd[k], cc[k]); if (t > lo) lo = t; }
                    else if (cc[k] < 0) { i64 t = fdiv(dd[k], cc[k]); if (t < hi) hi = t; }
                    else if (dd[k] > 0) empty = 1;
                }
                if (empty || lo > hi) continue;
                if (!odd1) { if (!(Py & 1)) continue; step = 1; }
                else { if (((Py + lo) & 1) == 0) lo++; if (lo > hi) continue; step = 2; }
                K = (hi - lo) / step + 1; m0 = Px + lo * x1; n0 = Py + lo * y1; sx = step * x1; sy = step * y1;
                cnt_rows++; cnt_pts += (u64)K;
                r1m = (int)(m0 % q1); r1n = (int)(n0 % q1); r2m = (int)(m0 % q2); r2n = (int)(n0 % q2);
                s1m = (int)(((sx % q1) + q1) % q1); s1n = (int)(((sy % q1) + q1) % q1);
                s2m = (int)(((sx % q2) + q2) % q2); s2n = (int)(((sy % q2) + q2) % q2);
                { i64 kk;
                  for (kk = 0; kk < K; kk++) {
                    if (T1[r1m * q1 + r1n]) {
                        cnt_stage[0]++;
                        if (T2[r2m * q2 + r2n]) { cnt_stage[1]++; slow(m0 + kk * sx, n0 + kk * sy); }
                    }
                    r1m += s1m; if (r1m >= q1) r1m -= q1; r1n += s1n; if (r1n >= q1) r1n -= q1;
                    r2m += s2m; if (r2m >= q2) r2m -= q2; r2n += s2n; if (r2n >= q2) r2n -= q2;
                  } }
            }
        }
    }
    cnt_lat++;
}

static void rec(int s, i64 C1, i64 C2) {
    int j;
    if (s == ns) {
        if (leaf >= leaf_first && leaf < leaf_last) {
            lattice(C1, C2);
            if ((leaf + 1) % LOGSTEP == 0) { fprintf(flog, "checkpoint: lattices 0..%llu done, points %llu, written %llu\n", leaf, cnt_pts, cnt_out); fflush(flog); }
        }
        leaf++; return;
    }
    for (j = 0; j < nc[s]; j++)
        rec(s + 1, (C1 + mulmod(((c1[s][j] % q[s]) + q[s]) % q[s], e[s], W)) % W, (C2 + mulmod(((c2[s][j] % q[s]) + q[s]) % q[s], e[s], W)) % W);
}

int main(int argc, char **argv) {
    FILE *f; int s, i, j; char word[32]; static char buf[4096];
    if (argc < 6) { fprintf(stderr, "usage: lg_sieve config X0 X1 outfile logfile [first [last]]\n"); return 1; }
    f = fopen(argv[1], "r"); if (!f) { perror("config"); return 1; }
    X0 = atoll(argv[2]); X1 = atoll(argv[3]);
    leaf_first = argc > 6 ? strtoull(argv[6], 0, 10) : 0; leaf_last = argc > 7 ? strtoull(argv[7], 0, 10) : ~(u64)0;
    if (X1 >= 2000000000LL) { fprintf(stderr, "X1 too large for the 32-bit residues\n"); return 1; }
    if (fscanf(f, "%31s %d", word, &ns) != 2 || strcmp(word, "WHEEL") || ns > MAXS) return 1;
    W = 1;
    for (s = 0; s < ns; s++) {
        if (fscanf(f, "%lld %d", &q[s], &nc[s]) != 2) return 1;
        c1[s] = malloc(sizeof(i64) * nc[s]); c2[s] = malloc(sizeof(i64) * nc[s]);
        for (j = 0; j < nc[s]; j++) if (fscanf(f, "%lld %lld", &c1[s][j], &c2[s][j]) != 2) return 1;
        W *= q[s];
    }
    for (s = 0; s < ns; s++) { i64 w = W / q[s]; e[s] = q[s] > 1 ? mulmod(w % W, invmod(w % q[s], q[s]), W) : 0; }
    if (fscanf(f, "%31s %d", word, &nt) != 2 || strcmp(word, "TEST") || nt > MAXT || nt < 2) return 1;
    for (i = 0; i < nt; i++) {
        int p, rm, rn, all = 1; int inv[2048];
        if (fscanf(f, "%d %4095s", &p, buf) != 2 || (int)strlen(buf) != p + 1 || p >= 2048) return 1;
        tp[i] = p; t2d[i] = malloc((size_t)p * p);
        for (j = 0; j <= p; j++) if (buf[j] != '1') all = 0;
        inv[0] = 0; for (rn = 1; rn < p; rn++) inv[rn] = (int)invmod(rn, p);
        for (rm = 0; rm < p; rm++) for (rn = 0; rn < p; rn++)
            t2d[i][rm * p + rn] = all ? 1 : (rn == 0 ? (rm == 0 ? 0 : buf[p] == '1') : buf[(rm * inv[rn]) % p] == '1');
    }
    fclose(f);
    fout = fopen(argv[4], "a"); flog = fopen(argv[5], "a"); if (!fout || !flog) return 1;
    fprintf(flog, "start: config %s X0 %lld X1 %lld W %lld slots %d tests %d lattices from %llu\n", argv[1], X0, X1, W, ns, nt, leaf_first); fflush(flog);
    rec(0, 0, 0);
    fprintf(flog, "done: lattices in the configuration %llu, processed %llu, rows %llu, points %llu, written %llu, non-coprime passing %llu\n", leaf, cnt_lat, cnt_rows, cnt_pts, cnt_out, cnt_noncoprime);
    fprintf(flog, "stages:"); for (i = 0; i < nt && i < 40; i++) fprintf(flog, " %d:%llu", tp[i], cnt_stage[i]); fprintf(flog, "\n");
    fclose(flog); fclose(fout);
    return 0;
}
