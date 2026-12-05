/* Written by an AI model (g2), not read by a person.
   EVIDENCE (search over F_p).  Rational plane sextics phi = (E, al, be) over F_p (binary forms of degree 6) such that
   at least NMIN of the nine cell forms l_c o phi are (nonzero constant) x (square of a cubic form).
   Parametrisation: for a non-concurrent basis triple (c1, c2, c3) of cells (argv), l_ck o phi = kap_k q_k^2 with
   q_1 in the GL2-orbit representatives of nonzero binary cubics {st(t-s), s(t^2-nu s^2), irreducible, s^2 t, s^3},
   kap_1 = 1 (scaling), q_2, q_3 all nonzero cubics, kap_2, kap_3 in {1, nu}.  The other six cell forms are linear
   combinations; tested against a table of the classes const x square.  Output: one line per hit
   "q1idx q2 kap2 q3 kap3 mask" (mask = bit set of totally even cells).
   usage: sextic_k3 p c1 c2 c3 nmin  (cells as indices 0..8 = (i+1)*3 + (j+1)) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int p, nu;
static int md(long a) { a %= p; return a < 0 ? a + p : a; }
static int inv(int a) { int r = 1, e = p - 2; long b = a; while (e) { if (e & 1) r = (int)((long)r * b % p); b = b * b % p; e >>= 1; } return r; }

/* polynomial helpers over F_p: arrays of length <= 8, deg -1 for zero */
static int pdeg(const int *a, int n) { for (int i = n - 1; i >= 0; i--) if (a[i]) return i; return -1; }
static int pgcd_deg(int *a, int na, int *b, int nb) {   /* degree of gcd (destroys a, b) */
    int da = pdeg(a, na), db = pdeg(b, nb);
    while (db >= 0) {
        while (da >= db) {   /* a -= (lc a / lc b) x^(da-db) b */
            long c = (long)a[da] * inv(b[db]) % p; int sh = da - db;
            for (int i = 0; i <= db; i++) a[i + sh] = md(a[i + sh] - c * b[i]);
            da = pdeg(a, na);
            if (da < 0) break;
        }
        int *t = a; a = b; b = t; int tn = na; na = nb; nb = tn; int td = da; da = db; db = td;
        if (db < 0) break;
    }
    return da;
}
static int rank3x7(int A[3][7]) {
    int M[3][7]; memcpy(M, A, sizeof M); int r = 0;
    for (int col = 0; col < 7 && r < 3; col++) {
        int piv = -1; for (int i = r; i < 3; i++) if (M[i][col]) { piv = i; break; }
        if (piv < 0) continue;
        int tmp[7]; memcpy(tmp, M[piv], sizeof tmp); memcpy(M[piv], M[r], sizeof tmp); memcpy(M[r], tmp, sizeof tmp);
        long iv = inv(M[r][col]);
        for (int i = 0; i < 3; i++) if (i != r && M[i][col]) { long c = M[i][col] * iv % p; for (int j = 0; j < 7; j++) M[i][j] = md(M[i][j] - c * M[r][j]); }
        r++;
    }
    return r;
}
/* evaluate homogeneous form f (coeff of t^i s^(6-i)) at (s,t) */
static int evalf(const int *f, int s, int t) { long v = 0, tp = 1; long sp[7]; sp[0] = 1; for (int i = 1; i < 7; i++) sp[i] = sp[i-1] * s % p;
    for (int i = 0; i < 7; i++) { v += (long)f[i] * tp % p * sp[6 - i]; tp = tp * t % p; } return (int)(v % p); }
static int birational(int A[3][7]) {
    /* fibre size through a few points (s0:t0) in P^1(F_p): gcd over t (s=1) of cross product comps, plus t=inf */
    int best = 99;
    for (int t0 = 0; t0 < p && t0 < 6; t0++) {
        int v[3]; for (int k = 0; k < 3; k++) v[k] = evalf(A[k], 1, t0);
        if (!v[0] && !v[1] && !v[2]) continue;
        int C[3][7];
        for (int i = 0; i < 7; i++) {
            C[0][i] = md((long)A[1][i] * v[2] - (long)A[2][i] * v[1]);
            C[1][i] = md((long)A[2][i] * v[0] - (long)A[0][i] * v[2]);
            C[2][i] = md((long)A[0][i] * v[1] - (long)A[1][i] * v[0]);
        }
        int g[8] = {0}, ng = 7; memcpy(g, C[0], sizeof(int) * 7);
        int dg = pdeg(g, 7);
        for (int k = 1; k < 3; k++) { int a[8], b[8]; memcpy(a, g, sizeof a); memcpy(b, C[k], sizeof(int) * 7); b[7] = 0;
            if (pdeg(b, 7) < 0) continue; if (dg < 0) { memcpy(g, b, sizeof g); dg = pdeg(g, 7); continue; }
            int aa[8], bb[8]; memcpy(aa, a, sizeof aa); memcpy(bb, b, sizeof bb);
            /* gcd polynomial itself needed: recompute with explicit Euclid keeping result */
            int *x = aa, *y = bb; int dx = pdeg(x, 8), dy = pdeg(y, 8);
            while (dy >= 0) { while (dx >= dy && dx >= 0) { long c = (long)x[dx] * inv(y[dy]) % p; int sh = dx - dy;
                    for (int i = 0; i <= dy; i++) x[i + sh] = md(x[i + sh] - c * y[i]); dx = pdeg(x, 8); }
                int *tt = x; x = y; y = tt; int td = dx; dx = dy; dy = td; }
            memcpy(g, x, sizeof(int) * 8); dg = dx; }
        /* count also a common zero at t = infinity: leading coeffs of all C zero */
        int inf = (C[0][6] == 0 && C[1][6] == 0 && C[2][6] == 0) ? 1 : 0;
        int fib = (dg < 0 ? 99 : dg) + inf;
        if (fib < best) best = fib;
    }
    return best;
}

static long idx7(const int *f) { long k = 0; for (int i = 6; i >= 0; i--) k = k * p + f[i]; return k; }
int main(int argc, char **argv) {
    p = atoi(argv[1]); int cb[3] = {atoi(argv[2]), atoi(argv[3]), atoi(argv[4])}; int nmin = atoi(argv[5]);
    for (nu = 2; nu < p; nu++) { int ok = 1; for (int x = 1; x < p; x++) if ((long)x * x % p == nu) ok = 0; if (ok) break; }
    long N7 = 1; for (int i = 0; i < 7; i++) N7 *= p;
    unsigned char *SQ = calloc(N7, 1);
    long N4 = (long)p * p * p * p;
    int (*sq)[7] = malloc(sizeof(int[7]) * N4);
    for (long k = 0; k < N4; k++) {            /* cubic q = q0 s^3 + q1 s^2 t + q2 s t^2 + q3 t^3 (coeff of t^i) */
        int q[4]; long kk = k; for (int i = 0; i < 4; i++) { q[i] = kk % p; kk /= p; }
        int f[7] = {0}; for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) f[i + j] = (f[i + j] + q[i] * q[j]) % p;
        memcpy(sq[k], f, sizeof f);
        if (k == 0) continue;
        for (int c = 1; c < p; c++) { int g[7]; for (int i = 0; i < 7; i++) g[i] = (int)((long)c * f[i] % p); SQ[idx7(g)] = 1; }
    }
    /* cells: index (i+1)*3+(j+1), l_c = E + i al + j be */
    int L[9][3]; for (int a = 0; a < 9; a++) { L[a][0] = 1; L[a][1] = a / 3 - 1; L[a][2] = a % 3 - 1; }
    /* matrix M rows = L[cb[k]]; l_c = sum_k m[c][k] l_{cb[k]}, m[c] = L[c] M^{-1} */
    long M[3][3]; for (int r = 0; r < 3; r++) for (int s = 0; s < 3; s++) M[r][s] = md(L[cb[r]][s]);
    long det = md(M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0]) + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]));
    if (det == 0) { fprintf(stderr, "singular basis\n"); return 1; }
    long di = inv((int)det), Mi[3][3];
    for (int r = 0; r < 3; r++) for (int s = 0; s < 3; s++) {
        int r1 = (s + 1) % 3, r2 = (s + 2) % 3, s1 = (r + 1) % 3, s2 = (r + 2) % 3;   /* adjugate */
        Mi[r][s] = md((M[r1][s1] * M[r2][s2] - M[r1][s2] * M[r2][s1]) % p * di);
    }
    int m[9][3];
    for (int c = 0; c < 9; c++) for (int k = 0; k < 3; k++) { long v = 0; for (int s = 0; s < 3; s++) v += (long)L[c][s] * Mi[s][k]; m[c][k] = md(v); }
    for (int k = 0; k < 3; k++) for (int c = 0; c < 9; c++) if (c == cb[k]) { /* sanity */ for (int kk = 0; kk < 3; kk++) if (m[c][kk] != (kk == k)) { fprintf(stderr, "bad inverse\n"); return 1; } }
    /* q1 representatives */
    long reps[5]; int nrep = 0;
    { int q[4];
      /* s t (t - s) = s^2 t * (-1) + s t^2 : coeffs t^0..t^3 = 0, -1, 1, 0 */
      q[0]=0; q[1]=p-1; q[2]=1; q[3]=0; reps[nrep++] = q[0]+p*(q[1]+p*(q[2]+(long)p*q[3]));
      /* s (t^2 - nu s^2) = -nu s^3 + s t^2 */
      q[0]=md(-nu); q[1]=0; q[2]=1; q[3]=0; reps[nrep++] = q[0]+p*(q[1]+p*(q[2]+(long)p*q[3]));
      /* irreducible monic cubic t^3 + a t + b: find one with no root */
      for (int a = 0; a < p && nrep < 3; a++) for (int b = 0; b < p && nrep < 3; b++) {
          int root = 0; for (int x = 0; x < p; x++) if (md((long)x*x*x + (long)a*x + b) == 0) root = 1;
          if (!root) { q[0]=b; q[1]=a; q[2]=0; q[3]=1; reps[nrep++] = q[0]+p*(q[1]+p*(q[2]+(long)p*q[3])); } }
      q[0]=0; q[1]=1; q[2]=0; q[3]=0; reps[nrep++] = q[0]+p*(q[1]+p*(q[2]+(long)p*q[3]));   /* s^2 t */
      q[0]=1; q[1]=0; q[2]=0; q[3]=0; reps[nrep++] = q[0]+p*(q[1]+p*(q[2]+(long)p*q[3]));   /* s^3 */
    }
    int kaps[2] = {1, nu};
    long hits = 0, ndeg = 0, nbase = 0, nnonbir = 0;
    int others[6], no = 0; for (int c = 0; c < 9; c++) if (c != cb[0] && c != cb[1] && c != cb[2]) others[no++] = c;
    for (int r = 0; r < nrep; r++) {
        int *A1 = sq[reps[r]];
        for (long k2 = 1; k2 < N4; k2++) for (int e2 = 0; e2 < 2; e2++) {
            int A2[7]; for (int i = 0; i < 7; i++) A2[i] = sq[k2][i] * kaps[e2] % p;
            /* partial sums for the six other cells */
            int P12[6][7];
            for (int o = 0; o < 6; o++) { int c = others[o]; for (int i = 0; i < 7; i++) P12[o][i] = (m[c][0] * A1[i] + m[c][1] * A2[i]) % p; }
            for (long k3 = 1; k3 < N4; k3++) for (int e3 = 0; e3 < 2; e3++) {
                int need = nmin - 3, fail = 0, mask = (1 << cb[0]) | (1 << cb[1]) | (1 << cb[2]);
                for (int o = 0; o < 6; o++) {
                    int c = others[o], f[7], nz = 0;
                    for (int i = 0; i < 7; i++) { f[i] = (P12[o][i] + m[c][2] * sq[k3][i] * kaps[e3]) % p; nz |= f[i]; }
                    if (nz && SQ[idx7(f)]) { mask |= 1 << c; need--; }
                    else if (6 - o - 1 < need) { fail = 1; break; }
                }
                if (!fail && need <= 0) {
                    int A[3][7]; for (int i = 0; i < 7; i++) { A[0][i] = A1[i]; A[1][i] = A2[i]; A[2][i] = sq[k3][i] * kaps[e3] % p; }
                    if (rank3x7(A) < 3) { ndeg++; continue; }
                    /* common factor of q1, q2, q3 (base points) */
                    int qa[4], qb[4], qc[4]; long kk;
                    kk = reps[r]; for (int i = 0; i < 4; i++) { qa[i] = kk % p; kk /= p; }
                    kk = k2; for (int i = 0; i < 4; i++) { qb[i] = kk % p; kk /= p; }
                    kk = k3; for (int i = 0; i < 4; i++) { qc[i] = kk % p; kk /= p; }
                    /* homogeneous gcd: use dehomogenised gcd + check common root at infinity (coefficient of t^3) */
                    int a1[8] = {0}, b1[8] = {0}; memcpy(a1, qa, sizeof qa); memcpy(b1, qb, sizeof qb);
                    int g1[8]; { int *x = a1, *y = b1; int dx = pdeg(x, 8), dy = pdeg(y, 8);
                        while (dy >= 0) { while (dx >= dy && dx >= 0) { long c = (long)x[dx] * inv(y[dy]) % p; int sh = dx - dy;
                            for (int i = 0; i <= dy; i++) x[i + sh] = md(x[i + sh] - c * y[i]); dx = pdeg(x, 8); }
                            int *tt = x; x = y; y = tt; int td = dx; dx = dy; dy = td; }
                        memcpy(g1, x, sizeof g1); }
                    int c1[8] = {0}; memcpy(c1, qc, sizeof qc);
                    int dgc = pgcd_deg(g1, 8, c1, 8);
                    int infc = (qa[3] == 0 && qb[3] == 0 && qc[3] == 0);
                    if (dgc > 0 || infc) { nbase++; continue; }
                    int fib = birational(A);
                    if (fib != 1) { nnonbir++; continue; }
                    printf("%d %ld %d %ld %d %d\n", r, k2, kaps[e2], k3, kaps[e3], mask); hits++; }
            }
        }
    }
    fprintf(stderr, "p=%d basis %d %d %d nmin %d: %ld good hits (rank<3: %ld, base points: %ld, not birational: %ld)\n", p, cb[0], cb[1], cb[2], nmin, hits, ndeg, nbase, nnonbir);
    return 0;
}
