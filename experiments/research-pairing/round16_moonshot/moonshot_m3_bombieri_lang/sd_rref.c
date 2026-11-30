/* Written by an AI model, not read by a person.
   Reduced row echelon form modulo a prime p < 2^26, entries stored as doubles in [0, p).
   Used by sd_common.py (compiled at run time with gcc into this folder). */
#include <math.h>
#include <stdlib.h>

static double inv_mod(double a, double p) {
    long long t = 0, newt = 1, r = (long long)p, newr = (long long)a;
    while (newr != 0) {
        long long q = r / newr, tmp;
        tmp = t - q * newt; t = newt; newt = tmp;
        tmp = r - q * newr; r = newr; newr = tmp;
    }
    if (t < 0) t += (long long)p;
    return (double)t;
}

/* A: R x C row-major.  pivcol[i] = pivot column of row i (i < rank).  Returns the rank. */
int sd_rref(double *A, int R, int C, double p, int *pivcol) {
    const double pinv = 1.0 / p;
    int rank = 0;
    for (int c = 0; c < C && rank < R; c++) {
        int piv = -1;
        for (int r = rank; r < R; r++) if (A[(size_t)r * C + c] != 0.0) { piv = r; break; }
        if (piv < 0) continue;
        double *prow = A + (size_t)rank * C, *qrow = A + (size_t)piv * C;
        if (piv != rank) for (int k = 0; k < C; k++) { double t = prow[k]; prow[k] = qrow[k]; qrow[k] = t; }
        double iv = inv_mod(prow[c], p);
        for (int k = c; k < C; k++) {
            double x = prow[k] * iv; x -= p * floor(x * pinv);
            if (x < 0) x += p; if (x >= p) x -= p; prow[k] = x;
        }
        for (int r = 0; r < R; r++) {
            if (r == rank) continue;
            double *row = A + (size_t)r * C;
            double f = row[c];
            if (f == 0.0) continue;
            for (int k = c; k < C; k++) {
                double x = row[k] - f * prow[k];
                x -= p * floor(x * pinv);
                if (x < 0) x += p; if (x >= p) x -= p;
                row[k] = x;
            }
        }
        pivcol[rank++] = c;
    }
    return rank;
}
