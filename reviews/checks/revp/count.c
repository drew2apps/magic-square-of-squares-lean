// Written with Claude (an AI model): a program of the separate AI review REV-P, 6 December 2026 (UTC), of Theorem P of the
// forced-class research (round r31); copied by INT31 (release 0.9.1) unchanged below these two lines. Not checked by a person.
/* REV-P (AI-written review code, Claude): independent count of tier-A partner classes ordered by N.
   A class is (r, s): r odd, s even, r, s > 0, gcd(r, s) = 1, N = r^2 + s^2 <= X.
   Members: odd m = r + s, n = |r - s|;  OP R = max(r, s), S = min(r, s).
   Tier-A tests re-typed from gen_census1000.py closed(): mod-q class tables (34 primes), cond8, cond32,
   "p in five divides m^2+n^2 exactly once"; plus IsMSS.edge_norm's P5 (every p = 5 mod 8 to an even power).
   Usage: count X modp_classes.txt out.txt [nthreads] [both]
   With 'both', the census test is evaluated on both members for every pair (partner-invariance check). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <pthread.h>

typedef unsigned long long u64;
static int NQ = 0, Qp[64];
static unsigned char *Codd[64];   /* Codd[k][rq*q + sq]: odd member closed at q (from r mod q, s mod q) */
static unsigned char *Cop[64];    /* Cop[k][rq*q + sq]: OP member closed at q */
static unsigned char *intab[64];
static const int five[19] = {5,13,29,37,53,61,109,149,157,173,181,269,373,541,557,701,773,3461,12277};
static u64 X; static int BOTH = 0, NT = 1;
static int *primes; static int np;

static long modinv(long a, long q) { long t = 0, nt = 1, r = q, nr = a % q; if (nr < 0) nr += q;
  while (nr) { long qq = r / nr, tmp; tmp = t - qq * nt; t = nt; nt = tmp; tmp = r - qq * nr; r = nr; nr = tmp; }
  if (t < 0) t += q; return t; }
static int cond8(u64 a, u64 b) { return (a % 4 == 2 && b % 2 == 1) || (b % 4 == 2 && a % 2 == 1); }
static int cond32(u64 a, u64 b) { int x = a % 8, y = b % 8;
  return ((x == 1 || x == 7) && (y == 3 || y == 5)) || ((x == 3 || x == 5) && (y == 1 || y == 7)); }
/* census closed() on ratio a : b (any order; tables are symmetric, checked separately) */
static int closed_ratio(u64 a, u64 b) {
  for (int k = 0; k < NQ; k++) { long q = Qp[k]; long bq = b % q; if (bq) { long x = (long)((a % q) * modinv(bq, q) % q); if (intab[k][x]) return 1; } }
  if (cond8(a, b) || cond32(a, b)) return 1;
  unsigned __int128 s = (unsigned __int128)a * a + (unsigned __int128)b * b;
  for (int i = 0; i < 19; i++) { u64 p = five[i]; if (s % p == 0 && s % (p * p) != 0 && b % p != 0) return 1; }
  return 0; }
static u64 gcdu(u64 a, u64 b) { while (b) { u64 t = a % b; a = b; b = t; } return a; }
static u64 powmod(u64 b, u64 e, u64 m) { unsigned __int128 r = 1, x = b % m; while (e) { if (e & 1) r = r * x % m; x = x * x % m; e >>= 1; } return (u64)r; }

typedef struct { int tid; FILE *f; u64 pairs, cheap_surv, disagree, tierA; } targ;
static pthread_mutex_t mtx = PTHREAD_MUTEX_INITIALIZER;

static void *work(void *vp) {
  targ *A = (targ *)vp; char line[512];
  u64 rmax = (u64)sqrtl((long double)X); while ((rmax + 1) * (rmax + 1) <= X) rmax++;
  int rq[64];
  long cnt = 0;
  for (u64 r = 1; r <= rmax; r += 2) {
    if ((cnt++ % NT) != (u64)A->tid) continue;
    for (int k = 0; k < NQ; k++) rq[k] = r % Qp[k];
    for (u64 s = 2; r * r + s * s <= X; s += 2) {
      A->pairs++;
      u64 m = r + s, n = r > s ? r - s : s - r, R = r > s ? r : s, S = r > s ? s : r;
      int c1 = 0, c2 = 0;
      if (BOTH) { if (gcdu(r, s) != 1) continue; c1 = closed_ratio(m, n); c2 = closed_ratio(R, S); if (c1 != c2) A->disagree++; if (c1 || c2) continue; }
      else {
        if (cond8(m, n) || cond32(m, n) || cond8(R, S) || cond32(R, S)) continue;
        int cl = 0;
        for (int k = 0; k < NQ; k++) { int q = Qp[k]; int sq = s % q; if (Codd[k][rq[k] * q + sq] || Cop[k][rq[k] * q + sq]) { cl = 1; break; } }
        if (cl) continue;
        if (gcdu(r, s) != 1) continue;
        c1 = closed_ratio(m, n); c2 = closed_ratio(R, S); if (c1 != c2) A->disagree++; if (c1 || c2) continue;
      }
      A->cheap_surv++;
      /* factor N, apply P5 */
      u64 N = r * r + s * s, M = N; int ok = 1, inF = 1, nS = 0, allplus = 1, allminus = 1, halfpar = 0, gauss = 1;
      u64 pl[64]; int el[64], nf = 0;
      for (int i = 0; i < np; i++) { u64 p = primes[i]; if (p * p > M) break; if (M % p == 0) { int e = 0; while (M % p == 0) { M /= p; e++; } pl[nf] = p; el[nf++] = e; } }
      if (M > 1) { pl[nf] = M; el[nf++] = 1; }
      for (int i = 0; i < nf; i++) { u64 p = pl[i]; int e = el[i];
        if (p % 4 == 3 || p == 2) { fprintf(stderr, "impossible prime %llu in N=%llu\n", p, N); exit(1); }
        if (p % 8 == 5) { if (e % 2) { ok = 0; break; } inF = 0; nS++; halfpar ^= (e / 2) & 1; }
        else { u64 t = powmod(2, (p - 1) / 4, p); int q4 = (t == 1) ? 1 : (t == p - 1 ? -1 : 0); if (!q4) { fprintf(stderr, "quartic symbol not +-1\n"); exit(1); } if (e % 2) gauss *= q4; } }
      if (!ok) continue;
      /* d = product of primes with odd exponent; (d/p) for p in S */
      for (int i = 0; i < nf; i++) if (pl[i] % 8 == 5) { u64 p = pl[i]; u64 dm = 1; for (int j = 0; j < nf; j++) if (el[j] % 2) dm = (u64)((unsigned __int128)dm * (pl[j] % p) % p);
          u64 L = powmod(dm, (p - 1) / 2, p); if (L == 1) allminus = 0; else allplus = 0; }
      u64 rt = (u64)sqrtl((long double)N); while (rt * rt > N) rt--; while ((rt + 1) * (rt + 1) <= N) rt++;
      int sq = (rt * rt == N);
      A->tierA++;
      snprintf(line, sizeof line, "%llu %llu %llu %d %d %d %d %d %d %d %d\n", r, s, N, sq, inF, nS, allplus, allminus, halfpar, (int)(s % 8), gauss);
      pthread_mutex_lock(&mtx); fputs(line, A->f); pthread_mutex_unlock(&mtx);
    }
  }
  return NULL; }

int main(int argc, char **argv) {
  X = strtoull(argv[1], 0, 10); FILE *tf = fopen(argv[2], "r"); FILE *out = fopen(argv[3], "w");
  if (argc > 4) NT = atoi(argv[4]); if (argc > 5 && !strcmp(argv[5], "both")) BOTH = 1;
  int p, rr; while (fscanf(tf, "%d %d", &p, &rr) == 2) { int k; for (k = 0; k < NQ; k++) if (Qp[k] == p) break;
    if (k == NQ) { Qp[NQ] = p; intab[NQ] = calloc(p, 1); NQ++; } intab[k][rr] = 1; }
  for (int k = 0; k < NQ; k++) { int q = Qp[k]; Codd[k] = calloc((size_t)q * q, 1); Cop[k] = calloc((size_t)q * q, 1);
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) {
      int mm = (a + b) % q, nn = ((a - b) % q + q) % q;  /* odd member m = r+s, n = r-s up to sign */
      if (nn) Codd[k][a * q + b] = intab[k][(long)mm * modinv(nn, q) % q];
      if (b) Cop[k][a * q + b] = intab[k][(long)a * modinv(b, q) % q];   /* OP member r : s (order irrelevant) */
    } }
  u64 lim = (u64)sqrtl((long double)X) + 2; char *sv = calloc(lim + 1, 1); primes = malloc(sizeof(int) * (lim / 2 + 10)); np = 0;
  for (u64 i = 2; i <= lim; i++) if (!sv[i]) { primes[np++] = (int)i; for (u64 j = i * i; j <= lim; j += i) sv[j] = 1; }
  pthread_t th[16]; targ ta[16];
  for (int t = 0; t < NT; t++) { ta[t] = (targ){t, out, 0, 0, 0, 0}; pthread_create(&th[t], 0, work, &ta[t]); }
  u64 P = 0, C = 0, D = 0, T = 0;
  for (int t = 0; t < NT; t++) { pthread_join(th[t], 0); P += ta[t].pairs; C += ta[t].cheap_surv; D += ta[t].disagree; T += ta[t].tierA; }
  fclose(out);
  printf("X %llu pairs_scanned %llu census_survivors(both members, coprime) %llu member_disagreements %llu tierA_classes(incl. N square) %llu\n", X, P, C, D, T);
  return 0; }
