// L4-3: seven-square configurations e^2, e^2 +- x1, e^2 +- x2, e^2 +- (x1 + x2) (Brunori's question) and nine-square
// configurations (x1, x2, x1 + x2, x1 - x2 all deviations: a 3x3 magic square of squares) with centre root
// e = p^a q^b r^c, p < q < r primes = 1 (mod 4). Written by an AI model; not read by a person. Experiment, not counted;
// nothing here changes the census.
//
// Deviations (Lemma 1 of NOTES_L4.md, for any number of primes): index k = (k1, k2, k3), 0 <= kj <= 2 aj,
// x(k) = Im(w), w = prod_j pij^(2 kj) pij'^(4 aj - 2 kj); mirror(k) = (2a - k1, 2b - k2, 2c - k3) gives -x; k = (a, b, c)
// gives 0. D = { x(k) : k != (a, b, c) }, |D| = (2a + 1)(2b + 1)(2c + 1) - 1, closed under negation; distinct classes
// {k, mirror(k)} give distinct |x|. A relation is y1 + y2 + y3 = 0 with y1, y2, y3 in D in pairwise distinct classes
// (equivalently x1 + x2 = x3 with three distinct |x|); x(k) is divisible by pj iff 0 < kj < 2 aj.
//
// Arithmetic: residues mod M = 2^61 - 1 (and, for the CASEA flags, residues mod p, q, r). Every residue hit is only a
// candidate, printed (CAND, CASEA, COLL, NINE) and decided with exact integers by l4_check3.py. An exact relation holds
// mod M, and the classes are compared by index, never by residue, so no exact relation is missed.
//
// Modes:
//   three  R A B C k K   every centre p^a q^b r^c, p < q < r < R, 1 <= a <= A, 1 <= b <= B, 1 <= c <= C, only the prime
//                        triples whose index j (lexicographic in (r, q, p) order) has j % K == k. Unpruned: the whole of
//                        D in a hash; every (u, v) in D x D; CAND when u + v is in D with three distinct classes, NINE
//                        when also u - v is in D with four distinct classes (a magic square of nine squares).
//   threep R A B C k K   the same centres, pruned by Lemma 3 of NOTES_L4.md prime by prime: a configuration in which
//                        some prime divides two of y1, y2, y3 reduces to a smaller centre, so it is enough to find the
//                        relations in which each prime divides at most one of them. Assigning each prime to the one y it
//                        may divide, up to the symmetry of y1 + y2 + y3 = 0, gives three patterns (NOTES_L4.md, L4-3):
//                        A  all three primes on y1:  y2, y3 in Co (prime to p, q, r; 8 values), y1 = -(y2 + y3); then
//                           (pattern B covers the rest) y1 may be taken divisible by p, q and r: flagged (CASEA) when
//                           y2 + y3 = 0 mod p, mod q and mod r, y3 != -y2; decided exactly.
//                        B  two primes on y1, the third prime t on y2: y3 in Co, y2 in P(not t) (prime to the two
//                           others: 4 (2 a_t + 1) values), y1 = -(y2 + y3) looked up in P(t) (prime to t: 2 (2 a_i + 1)
//                           (2 a_j + 1) values); one pass for each choice of t.
//                        C  one prime on each: y1 in P(q, r), y2 in P(p, r), y3 in P(p, q); the two smaller sets are
//                           looped, -(y1 + y2) looked up in a hash of the largest.
//   threepplant ...      as threep, and each pattern-B and pattern-C hash also holds, for every pair the pattern loops
//                        over, the value -(y2 + y3) with an index (a class) of its own: a positive control of the
//                        finder. Every such pair whose two looped values are in distinct classes must be found: per
//                        centre 32 (2 a_t + 1) - 16 pairs for each t in pattern B and 16 W W' - 16 in pattern C (W, W'
//                        the two smaller of 2a + 1, 2b + 1, 2c + 1); the SUMMARY gives the totals (plantB, plantC).
// Output: the candidate lines, then SUMMARY with the centres, the values, a checksum (sum of x^2 over D mod M, mode
// three) that l4_brute3.py recomputes by enumerating s, and the counts.
// Usage: l4_three three|threep|threepplant R A B C k K
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
static const u64 M = (1ULL << 61) - 1;
static inline u64 md(u128 x){ u64 r = (u64)(x & M) + (u64)(x >> 61); r = (r & M) + (r >> 61); return r >= M ? r - M : r; }
static inline u64 ad(u64 a, u64 b){ u64 r = a + b; return r >= M ? r - M : r; }
static inline u64 ng(u64 a){ return a ? M - a : 0; }
typedef struct { u64 r, i; } G;
static inline G gm(G x, G y){ G z = { ad(md((u128)x.r*y.r), ng(md((u128)x.i*y.i))), ad(md((u128)x.r*y.i), md((u128)x.i*y.r)) }; return z; }
typedef struct { u64 r, i; } Gs;                          // a Gaussian integer mod a small odd prime
static inline Gs gsm(Gs x, Gs y, u64 m){ Gs z = { (x.r*y.r % m + m - x.i*y.i % m) % m, (x.r*y.i + x.i*y.r) % m }; return z; }
static Gs gspow(Gs x, u64 e, u64 m){ Gs r = {1, 0}; while(e){ if(e & 1) r = gsm(r, x, m); x = gsm(x, x, m); e >>= 1; } return r; }

static int isprime(u64 n){ if(n < 2) return 0; for(u64 d = 2; d*d <= n; d++) if(n % d == 0) return 0; return 1; }
static u64 isq(u64 n){ u64 r = (u64)sqrtl((long double)n); while(r*r > n) r--; while((r+1)*(r+1) <= n) r++; return r; }
static void twosq(u64 p, u64 *u, u64 *v){                // p = u^2 + v^2, u > v > 0
  for(u64 a = 1; a*a < p; a++){ u64 b = isq(p - a*a); if(b*b == p - a*a && a > b){ *u = a; *v = b; return; } }
  fprintf(stderr, "no two squares %llu\n", p); exit(4); }

#define HB 17
#define HS (1 << HB)
static u64 hk[HS]; static int hv[HS]; static u64 hu[HS]; static u64 hst = 1; static int hcoll;
static inline unsigned hh(u64 x){ return (unsigned)((x * 0x9E3779B97F4A7C15ULL) >> (64 - HB)); }
static inline void hput(u64 x, int idx){ unsigned h = hh(x); while(hu[h] == hst){ if(hk[h] == x){ if(hv[h] != idx) hcoll = 1; return; } h = (h + 1) & (HS - 1); }
  hu[h] = hst; hk[h] = x; hv[h] = idx; }
static inline int hget(u64 x){ unsigned h = hh(x); while(hu[h] == hst){ if(hk[h] == x) return hv[h]; h = (h + 1) & (HS - 1); } return -1; }
static inline void hreset(void){ hst++; hcoll = 0; }

static u64 P[200000], PU[200000], PV[200000]; static int np;
#define EMAX 64
static G X[3][2*EMAX + 1];                                // X[j][k] = pij^(2k) pij'^(4 aj - 2k) mod M
static G pw[3][4*EMAX + 1], pc[3][4*EMAX + 1];
static void powers(int s, u64 u, u64 v, int n){ G a = {u, v}, b = {u, M - v}; pw[s][0] = pc[s][0] = (G){1, 0};
  for(int j = 1; j <= n; j++){ pw[s][j] = gm(pw[s][j-1], a); pc[s][j] = gm(pc[s][j-1], b); } }
static int MIR;                                            // packed index k1 W2 W3 + k2 W3 + k3; mirror = MIR - index
static inline int cls(int i){ return i > MIR ? -1 - i : (i < MIR - i ? i : MIR - i); }   // i > MIR: planted, own class
static u64 centres, nvals, chk, ncand, nnine, ncoll, ncasea, nplant[4];
#define VMAX 300000
static u64 V[VMAX]; static int I[VMAX];
static u64 S[3][1000]; static int SI[3][1000]; static int ns[3];

int main(int argc, char **argv){
  if(argc != 8){ fprintf(stderr, "usage: l4_three three|threep|threepplant R A B C k K\n"); return 2; }
  const char *mode = argv[1]; u64 R = strtoull(argv[2], 0, 10); int A[3] = { atoi(argv[3]), atoi(argv[4]), atoi(argv[5]) };
  u64 k = strtoull(argv[6], 0, 10), K = strtoull(argv[7], 0, 10);
  int full = !strcmp(mode, "three"), plant = !strcmp(mode, "threepplant"), pruned = !strcmp(mode, "threep") || plant;
  if(!(full || pruned) || R > 2600000 || K < 1 || k >= K){ fprintf(stderr, "bad arguments\n"); return 2; }
  for(int j = 0; j < 3; j++) if(A[j] < 1 || A[j] > EMAX){ fprintf(stderr, "exponents 1..%d\n", EMAX); return 2; }
  if(full && (2*A[0] + 1)*(2*A[1] + 1)*(2*A[2] + 1) > 40000){ fprintf(stderr, "three: |D| <= 40000\n"); return 2; }
  if(pruned && 2*(2*A[0] + 1)*(2*A[1] + 1) + 2*(2*A[0] + 1)*(2*A[2] + 1) + 2*(2*A[1] + 1)*(2*A[2] + 1) > 60000){ fprintf(stderr, "threep: hash sizes\n"); return 2; }
  for(u64 p = 5; p < R; p += 4) if(isprime(p)){ P[np] = p; twosq(p, &PU[np], &PV[np]); np++; }
  u64 tidx = 0, triples = 0;
  for(int i3 = 0; i3 < np; i3++) for(int i2 = 0; i2 < i3; i2++) for(int i1 = 0; i1 < i2; i1++, tidx++){
    if(tidx % K != k) continue;
    triples++;
    u64 pr[3] = { P[i1], P[i2], P[i3] }, uu[3] = { PU[i1], PU[i2], PU[i3] }, vv[3] = { PV[i1], PV[i2], PV[i3] };
    for(int j = 0; j < 3; j++) powers(j, uu[j], vv[j], 4*A[j]);
    for(int a1 = 1; a1 <= A[0]; a1++) for(int a2 = 1; a2 <= A[1]; a2++) for(int a3 = 1; a3 <= A[2]; a3++){
      int a[3] = { a1, a2, a3 }, W[3] = { 2*a1 + 1, 2*a2 + 1, 2*a3 + 1 };
      centres++;
      for(int j = 0; j < 3; j++) for(int kk = 0; kk <= 2*a[j]; kk++) X[j][kk] = gm(pw[j][2*kk], pc[j][4*a[j] - 2*kk]);
      MIR = (2*a1)*W[1]*W[2] + (2*a2)*W[2] + 2*a3;
#define PACK(k1, k2, k3) ((k1)*W[1]*W[2] + (k2)*W[2] + (k3))
      if(full){ int n = 0; hreset();
        for(int k1 = 0; k1 < W[0]; k1++) for(int k2 = 0; k2 < W[1]; k2++){ G x12 = gm(X[0][k1], X[1][k2]);
          for(int k3 = 0; k3 < W[2]; k3++){ if(k1 == a1 && k2 == a2 && k3 == a3) continue; G w = gm(x12, X[2][k3]);
            V[n] = w.i; I[n] = PACK(k1, k2, k3); hput(w.i, I[n]); n++; chk = ad(chk, md((u128)w.i*w.i)); } }
        nvals += n; int coll = hcoll, cand = 0, nine = 0;
        for(int x = 0; x < n; x++) for(int y = 0; y < n; y++){ int iw = hget(ad(V[x], V[y])); if(iw < 0) continue;
          int cu = cls(I[x]), cv = cls(I[y]), cw = cls(iw); if(cu == cv || cu == cw || cv == cw) continue;
          cand = 1; int iz = hget(ad(V[x], ng(V[y]))); if(iz < 0) continue; int cz = cls(iz);
          if(cz != cu && cz != cv && cz != cw) nine = 1; }
        if(coll){ ncoll++; printf("COLL three p=%llu q=%llu r=%llu a=%d b=%d c=%d\n", pr[0], pr[1], pr[2], a1, a2, a3); }
        if(cand){ ncand++; printf("CAND three p=%llu q=%llu r=%llu a=%d b=%d c=%d\n", pr[0], pr[1], pr[2], a1, a2, a3); }
        if(nine){ nnine++; printf("NINE three p=%llu q=%llu r=%llu a=%d b=%d c=%d\n", pr[0], pr[1], pr[2], a1, a2, a3); }
        continue; }
      // pruned. Co: the 8 corners. S[t]: values prime to the two primes other than t (k_i in {0, 2 a_i} for i != t).
      G Co[8]; int CoI[8]; u64 Cov[8];
      for(int e = 0; e < 8; e++){ int k1 = (e & 4) ? 2*a1 : 0, k2 = (e & 2) ? 2*a2 : 0, k3 = (e & 1) ? 2*a3 : 0;
        Co[e] = gm(gm(X[0][k1], X[1][k2]), X[2][k3]); CoI[e] = PACK(k1, k2, k3); Cov[e] = Co[e].i; }
      for(int t = 0; t < 3; t++){ ns[t] = 0; int o1 = t == 0 ? 1 : 0, o2 = t == 2 ? 1 : 2;      // the other two
        for(int e = 0; e < 4; e++){ int ko1 = (e & 2) ? 2*a[o1] : 0, ko2 = (e & 1) ? 2*a[o2] : 0; G y = gm(X[o1][ko1], X[o2][ko2]);
          for(int kt = 0; kt < W[t]; kt++){ int kk[3]; kk[t] = kt; kk[o1] = ko1; kk[o2] = ko2;
            if(kk[0] == a1 && kk[1] == a2 && kk[2] == a3) continue;     // cannot happen (ko at an end), kept for safety
            S[t][ns[t]] = gm(y, X[t][kt]).i; SI[t][ns[t]] = PACK(kk[0], kk[1], kk[2]); ns[t]++; } } }
      nvals += 8 + ns[0] + ns[1] + ns[2];
      int cand = 0, coll = 0;
      // pattern B, for each t: y3 in Co, y2 in S[t], -(y2 + y3) in H(t) = values prime to t (k_t in {0, 2 a_t})
      for(int t = 0; t < 3; t++){ hreset(); int o1 = t == 0 ? 1 : 0, o2 = t == 2 ? 1 : 2; int n = 0;
        for(int et = 0; et < 2; et++){ int kt = et ? 2*a[t] : 0;
          for(int k1 = 0; k1 < W[o1]; k1++){ G y = gm(X[t][kt], X[o1][k1]);
            for(int k2 = 0; k2 < W[o2]; k2++){ int kk[3]; kk[t] = kt; kk[o1] = k1; kk[o2] = k2;
              hput(gm(y, X[o2][k2]).i, PACK(kk[0], kk[1], kk[2])); n++; } } }
        if(plant){ int pi = MIR + 1; for(int x = 0; x < ns[t]; x++) for(int y = 0; y < 8; y++) hput(ng(ad(S[t][x], Cov[y])), pi++); }
        nvals += n; coll |= hcoll;
        for(int x = 0; x < ns[t]; x++) for(int y = 0; y < 8; y++){ int iw = hget(ng(ad(S[t][x], Cov[y]))); if(iw < 0) continue;
          int c1 = cls(SI[t][x]), c2 = cls(CoI[y]), c3 = cls(iw); if(c1 == c2 || c1 == c3 || c2 == c3) continue;
          if(iw > MIR) nplant[t]++;
          else cand = 1; } }
      // pattern C: y_t in S[t] for t = 0, 1, 2 (S[t] is prime to the two primes other than t, so prime t is on y_t)
      { int big = 0; for(int t = 1; t < 3; t++) if(ns[t] > ns[big]) big = t; int s1 = big == 0 ? 1 : 0, s2 = big == 2 ? 1 : 2;
        hreset(); for(int x = 0; x < ns[big]; x++) hput(S[big][x], SI[big][x]); coll |= hcoll;
        if(plant){ int pi = MIR + 1; for(int x = 0; x < ns[s1]; x++) for(int y = 0; y < ns[s2]; y++) hput(ng(ad(S[s1][x], S[s2][y])), pi++); }
        for(int x = 0; x < ns[s1]; x++) for(int y = 0; y < ns[s2]; y++){ int iw = hget(ng(ad(S[s1][x], S[s2][y]))); if(iw < 0) continue;
          int c1 = cls(SI[s1][x]), c2 = cls(SI[s2][y]), c3 = cls(iw); if(c1 == c2 || c1 == c3 || c2 == c3) continue;
          if(iw > MIR) nplant[3]++;
          else cand = 1; } }
      if(coll){ ncoll++; printf("COLL threep p=%llu q=%llu r=%llu a=%d b=%d c=%d\n", pr[0], pr[1], pr[2], a1, a2, a3); }
      if(cand){ ncand++; printf("CAND threep p=%llu q=%llu r=%llu a=%d b=%d c=%d\n", pr[0], pr[1], pr[2], a1, a2, a3); }
      // pattern A: corners y2, y3 (y3 != mirror y2) with y2 + y3 = 0 mod p, q and r, computed mod each prime directly
      { u64 res[3][8];
        for(int j = 0; j < 3; j++){ u64 m = pr[j];
          Gs Xs[3][2];                                       // the two end values of each prime's factor, mod m
          for(int i = 0; i < 3; i++){ Gs pi = { uu[i] % m, vv[i] % m }, pic = { uu[i] % m, (m - vv[i] % m) % m };
            Xs[i][0] = gspow(pic, 4*a[i], m); Xs[i][1] = gspow(pi, 4*a[i], m); }
          for(int e = 0; e < 8; e++) res[j][e] = gsm(gsm(Xs[0][(e >> 2) & 1], Xs[1][(e >> 1) & 1], m), Xs[2][e & 1], m).i; }
        int flag = 0;
        for(int x = 0; x < 8; x++) for(int y = 0; y < 8; y++){ if(y == 7 - x) continue;
          if((res[0][x] + res[0][y]) % pr[0] == 0 && (res[1][x] + res[1][y]) % pr[1] == 0 && (res[2][x] + res[2][y]) % pr[2] == 0) flag = 1; }
        if(flag){ ncasea++; printf("CASEA p=%llu q=%llu r=%llu a=%d b=%d c=%d\n", pr[0], pr[1], pr[2], a1, a2, a3); } }
    } }
  printf("SUMMARY %s R=%llu A=%d B=%d C=%d part=%llu/%llu primes=%d prime_triples=%llu centres=%llu values=%llu checksum=%llu cand=%llu nine=%llu coll=%llu casea=%llu plantB=%llu,%llu,%llu plantC=%llu\n",
         mode, R, A[0], A[1], A[2], k, K, np, triples, centres, nvals, full ? chk : 0, ncand, nnine, ncoll, ncasea, nplant[0], nplant[1], nplant[2], nplant[3]);
  return 0; }
