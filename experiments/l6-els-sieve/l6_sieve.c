/* L6 (round 15): the sieve of GOOD_PRIME.md section 3.3. Written by an AI model; not read by a person.
   Experiment (tier D), not counted; nothing here changes the census.

   Input: a table file of l6_tables.py (for each prime p, the projective classes r = m/n mod p kept for the tuple;
   r = p stands for n = 0 mod p). Every pair (m, n) with 1 <= n < m <= H is tested, except pairs with m, n both even or
   both divisible by 3 (never coprime): it survives iff gcd(m, n) = 1 and at every prime of the table its class is kept.
   Method: the first NW of the wheel primes 7, 17, 29, 37, 41, 53, 61, 73 (default NW = 7: Q = 16,925,294,911) give,
   for each choice of kept classes, one lattice {n = 0 mod Q2, m = R n mod Q1} (Q1 the product of the primes with an affine class,
   Q2 of those with class n = 0). Its points in the triangle are enumerated from a Lagrange-reduced basis. The other
   primes of the table (those that keep fewer than p + 1 classes) filter the points, the first four with
   incrementally updated residues and two-dimensional tables, the rest with an inverse table.
   A point with p | m and p | n at a filter prime is kept there; a pair with gcd(m, n) > 1 is never a survivor (it is
   counted in noncoprime). Such pairs can lie on several lattices (a pair = (0, 0) mod a wheel prime lies on the
   lattice of every class there), so the per-prime counts include them; they are uniform mod the filter primes.
   Per filter prime: the points that reached it and the points it kept, against the model
   (k (p - 1) + 1) / p^2 of a uniformly distributed pair mod p (k = the number of kept classes).
   Survivors: one line "S m n". Split: the class lattices are numbered in a fixed order and part PART of K does the
   lattices whose number = PART (mod K). SUMMARY at the end. Exact integers throughout (__int128 where needed).
   M0 (default 0): only pairs with m > M0 (a later range; the same lattices, the rows cut at m > M0).
   RULE (round 18, default 0): 1 adds the 2/5 law (LL-2: the exact local test passes at 2 iff 4 | m; LL-5: it passes at
   5 iff 25 | m^2 + n^2; proofs by the research session, review z42) to the wheel, for tau+ = (2,1,1,7) and
   tau- = (2,1,14,2) only: the class lattices start from m = 32 n or m = 68 n (mod 100), i.e. 4 | m and m = 7 n or 18 n
   (mod 25), which for coprime pairs is exactly 4 | m and 25 | m^2 + n^2 (m the larger entry). The rule only prunes
   the sieve; the exact stage (l6_exact.py) still tests 2 and 5. The lattices are numbered in the same fixed order,
   rule class first, so the parts of a RULE = 1 run are not those of a RULE = 0 run.
   usage: l6_sieve TABLE H PART K [NW [M0 [RULE]]]   (stdout) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef long long ll; typedef __int128 L;
#define MAXP 200
static int np; static int P[MAXP], K[MAXP]; static unsigned char *keep[MAXP];
static int W[] = {7, 17, 29, 37, 41, 53, 61, 73}; static int NW = 7;
static int wi[8];                         /* index in P of the wheel primes */
static int nf; static int F[MAXP], Fi[MAXP]; /* filter primes */
enum { NI = 4 };
static unsigned char *T2[NI];              /* T2[j][a * p + b], a = m mod p, b = n mod p */
static int *INV[MAXP];
static ll H, M0; static int PART, KP, RULE;
static ll ncls, mycls, npts, nskip, nsurv, nnc; static ll reach[MAXP], kept_[MAXP];

static int kept_ab(int fi, int a, int b) {
    int p = F[fi];
    if (b == 0) return a == 0 ? 1 : keep[Fi[fi]][p];
    return keep[Fi[fi]][(ll)a * INV[fi][b] % p];
}

static void test_row(ll m, ll n, ll dm, ll dn, ll cnt) {
    int a[NI], b[NI], da[NI], db[NI];
    for (int j = 0; j < NI && j < nf; j++) {
        int p = F[j]; a[j] = m % p; b[j] = n % p; da[j] = ((dm % p) + p) % p; db[j] = ((dn % p) + p) % p;
    }
    for (ll c = 0; c < cnt; c++) {
        npts++;
        if ((!(m & 1) && !(n & 1)) || (m % 3 == 0 && n % 3 == 0)) { nskip++; goto next; }
        {
            int j;
            for (j = 0; j < nf; j++) {
                reach[j]++;
                int ok;
                if (j < NI) ok = T2[j][a[j] * F[j] + b[j]];
                else ok = kept_ab(j, (int)(m % F[j]), (int)(n % F[j]));
                if (!ok) break;
                kept_[j]++;
            }
            if (j == nf) {
                ll g = m, h = n; while (h) { ll t = g % h; g = h; h = t; }
                if (g == 1) { nsurv++; printf("S %lld %lld\n", m, n); } else nnc++;
            }
        }
    next:
        m += dm; n += dn;
        for (int j = 0; j < NI && j < nf; j++) {
            a[j] += da[j]; if (a[j] >= F[j]) a[j] -= F[j];
            b[j] += db[j]; if (b[j] >= F[j]) b[j] -= F[j];
        }
    }
}

static ll fdiv(L a, L b) { L q = a / b; if ((a % b != 0) && ((a < 0) != (b < 0))) q--; return (ll)q; }
static ll cdiv(L a, L b) { return -fdiv(-a, b); }

/* points x u + y v with 1 <= n, n < m, m <= H, m > M0 */
static void enumerate(ll um, ll un, ll vm, ll vn) {
    L det = (L)um * vn - (L)un * vm;            /* +-Q */
    /* y = (um n - un m) / det at the vertices (0,0), (H,0), (H,H) of the closed triangle */
    L y1 = 0, y2 = (L)(-un) * H, y3 = (L)(um - un) * H;
    L lo = y1, hi = y1;
    if (y2 < lo) lo = y2;
    if (y2 > hi) hi = y2;
    if (y3 < lo) lo = y3;
    if (y3 > hi) hi = y3;
    ll ylo, yhi;
    if (det > 0) { ylo = cdiv(lo, det); yhi = fdiv(hi, det); } else { ylo = cdiv(hi, det); yhi = fdiv(lo, det); }
    for (ll y = ylo; y <= yhi; y++) {
        /* x un + y vn >= 1;  x (um - un) + y (vm - vn) >= 1;  x um + y vm <= H */
        L xlo = -((L)1 << 100), xhi = ((L)1 << 100); int empty = 0;
        L c[4][2] = {{un, 1 - (L)y * vn}, {um - un, 1 - (L)y * (vm - vn)}, {-um, (L)y * vm - H}, {um, M0 + 1 - (L)y * vm}};
        for (int k = 0; k < 4; k++) {          /* c0 x >= c1 */
            L a = c[k][0], b = c[k][1];
            if (a > 0) { L t = cdiv(b, a); if (t > xlo) xlo = t; }
            else if (a < 0) { L t = fdiv(b, a); if (t < xhi) xhi = t; }
            else if (b > 0) empty = 1;
        }
        if (empty || xlo > xhi) continue;
        ll x0 = (ll)xlo;
        test_row(x0 * um + y * vm, x0 * un + y * vn, um, un, (ll)(xhi - xlo + 1));
    }
}

static void lattice(ll Q1, ll Q2, ll R) {
    ll um = Q1, un = 0, vm = (ll)((L)R * Q2 % Q1), vn = Q2;
    /* Lagrange reduction */
    for (;;) {
        L nu = (L)um * um + (L)un * un, nv = (L)vm * vm + (L)vn * vn;
        if (nv < nu) { ll t = um; um = vm; vm = t; t = un; un = vn; vn = t; L s = nu; nu = nv; nv = s; }
        L d = (L)um * vm + (L)un * vn;
        /* q = round(d / nu) */
        L q = fdiv(2 * d + nu, 2 * nu);
        if (q == 0) break;
        vm -= (ll)(q * um); vn -= (ll)(q * un);
        L nv2 = (L)vm * vm + (L)vn * vn;
        if (nv2 >= nu) break;
    }
    enumerate(um, un, vm, vn);
}

static ll inv_mod(ll a, ll m) { ll g = m, x = 0, x1 = 1, a1 = a % m; if (a1 < 0) a1 += m;
    ll b = a1; while (b) { ll q = g / b, t = g - q * b; g = b; b = t; t = x - q * x1; x = x1; x1 = t; }
    return ((x % m) + m) % m; }

static void rec(int w, ll Q1, ll Q2, ll R) {
    if (w == NW) {
        if (ncls++ % KP == PART) { mycls++; lattice(Q1, Q2, R); }
        return;
    }
    int p = W[w], idx = wi[w];
    for (int r = 0; r <= p; r++) {
        if (!keep[idx][r]) continue;
        if (r == p) rec(w + 1, Q1, Q2 * p, R);
        else {
            /* R' = R mod Q1, R' = r mod p */
            ll Rn = R + Q1 * (ll)((L)(((r - R % p) % p + p) % p) * inv_mod(Q1 % p, p) % p);
            rec(w + 1, Q1 * p, Q2, Rn);
        }
    }
}

int main(int argc, char **argv) {
    if (argc < 5 || argc > 8) { fprintf(stderr, "usage: l6_sieve TABLE H PART K [NW [M0 [RULE]]]\n"); return 1; }
    if (argc >= 6) NW = atoi(argv[5]);
    if (argc >= 7) M0 = atoll(argv[6]);
    if (argc == 8) RULE = atoi(argv[7]);
    if (NW < 1 || NW > 8) { fprintf(stderr, "NW must be 1..8\n"); return 1; }
    FILE *f = fopen(argv[1], "r"); if (!f) { perror("table"); return 1; }
    H = atoll(argv[2]); PART = atoi(argv[3]); KP = atoi(argv[4]);
    char line[1 << 16];
    while (fgets(line, sizeof line, f)) {
        if (line[0] == '#') continue;
        char *s = line; int p = strtol(s, &s, 10), k = strtol(s, &s, 10);
        P[np] = p; K[np] = k; keep[np] = calloc(p + 1, 1);
        for (int i = 0; i < k; i++) keep[np][strtol(s, &s, 10)] = 1;
        np++;
    }
    fclose(f);
    for (int w = 0; w < NW; w++) { wi[w] = -1; for (int i = 0; i < np; i++) if (P[i] == W[w]) wi[w] = i;
        if (wi[w] < 0) { fprintf(stderr, "wheel prime %d missing\n", W[w]); return 1; } }
    for (int i = 0; i < np; i++) {
        int isw = 0; for (int w = 0; w < NW; w++) if (P[i] == W[w]) isw = 1;
        if (isw || K[i] == P[i] + 1) continue;
        F[nf] = P[i]; Fi[nf] = i; int p = P[i];
        INV[nf] = malloc(sizeof(int) * p); INV[nf][0] = 0;
        for (int b = 1; b < p; b++) INV[nf][b] = (int)inv_mod(b, p);
        nf++;
    }
    for (int j = 0; j < NI && j < nf; j++) {
        int p = F[j]; T2[j] = malloc((size_t)p * p);
        for (int a = 0; a < p; a++) for (int b = 0; b < p; b++) T2[j][a * p + b] = kept_ab(j, a, b);
    }
    printf("# l6_sieve %s %lld %d %d %d %lld %d. Written by an AI model; not read by a person.\n", argv[1], H, PART, KP, NW, M0, RULE);
    if (RULE) { rec(0, 100, 1, 32); rec(0, 100, 1, 68); } else rec(0, 1, 1, 0);
    printf("SUMMARY H=%lld M0=%lld part=%d K=%d NW=%d rule=%d lattices=%lld mine=%lld points=%lld skipped_both_even_or_3=%lld noncoprime=%lld survivors=%lld\n",
           H, M0, PART, KP, NW, RULE, ncls, mycls, npts, nskip, nnc, nsurv);
    for (int j = 0; j < nf; j++) {
        int p = F[j]; double model = ((double)K[Fi[j]] * (p - 1) + 1) / ((double)p * p);
        printf("FILTER p=%d k=%d reached=%lld kept=%lld model=%.6f observed=%.6f\n", p, K[Fi[j]], reach[j], kept_[j],
               model, reach[j] ? (double)kept_[j] / reach[j] : 0.0);
    }
    return 0;
}
