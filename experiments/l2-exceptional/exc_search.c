// L2: search of the exceptional surface. Written by an AI model; not read by a person. Experiment, not counted.
//
// A primitive magic square of squares is given by two ratios m : n and U : V (t = U/V) through (ratio_pairs.c)
//   2 e^2 = (m^2 + n^2)(U^2 + V^2),
//   F0 = m^2 V^2 + n^2 U^2,  F8 = n^2 V^2 + m^2 U^2,  L = e^2 - 2mnUV,  U4 = e^2 + 2mnUV,
// and the square needs F0, F8, L, U4 all squares (the four corners; the edges are squares identically).
// Exceptional family: m^2 + n^2 a square and U^2 + V^2 twice a square. The system is symmetric under exchanging
// the two ratios, so "the same with the types swapped" is this search with the bounds X, Y exchanged.
// Parametrisation (exact): (m, n) = the legs (max, min) of a primitive Pythagorean triple, m, n <= X, plus the
// trivial (1, 0); (U, V) = (r + s, |r - s|) for the legs r, s of a primitive Pythagorean triple, U <= Y (every
// coprime U > V > 0 with U^2 + V^2 = 2 w^2 arises once: r, s = (U +- V)/2), plus the trivial (1, 1).
// Degenerate: (m, n) = (1, 0) (t-side ratio 1 : 0) and (U, V) = (1, 1) (t = 1); with t^2 != 1 and n != 0 the
// other degenerate values t in {0, infinity} do not occur (V = 0 is impossible for U^2 + V^2 = 2 w^2).
// By the symmetries m <-> n (F0 <-> F8) and U -> -U (L <-> U4) one representative of each is enough.
// Arithmetic: X, Y <= 10^8, so m V, n U < 2^54, every form < 2^110; exact unsigned __int128.
// Filter (necessary conditions only): for each t and each of 16 primes 19 <= p <= 83, a table over (m mod p, n mod p)
// of whether F0 and F8 are squares mod p; a pair goes on only if F0 or F8 passes at every prime. (Small moduli are
// useless here: F0 is a square mod 3, 7, 9 and 64 for every pair of the family.) Then the low-bit and folding
// filters, an integer square root, and an exact check. Mode 'exact' (K = 1 only) tests every pair with no filter.
// Usage: exc_search X Y k K [--exact] [--min2] [--lo=X0,Y0] [--near=FILE]
//   the t-list entries j with j % K == k; --exact: no filter (K = 1 only); --min2: a pair is followed only while two
//   or more of the four forms can still be squares (so the counts of pairs with exactly one square are not made);
//   --lo=X0,Y0: only the pairs with m > X0 or U > Y0 (the box minus the box [X0] x [Y0]); --near=FILE: every pair
//   with a square form is written to FILE.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
static unsigned char q255[255], q257[257], q641[641], q7[7], q13[13], q97[97], q241[241], q673[673];
static unsigned char q65537[65537];
static void mk(unsigned char *t, unsigned M){ memset(t, 0, M); for(u64 x = 0; x < M; x++) t[x*x % M] = 1; }
static u64 gcd(u64 a, u64 b){ while(b){ u64 t = a % b; a = b; b = t; } return a; }
static u64 isqrt128(u128 v){ u64 r = (u64)sqrtl((long double)v); while((u128)r*r > v) r--; while((u128)(r+1)*(r+1) <= v) r++; return r; }
static inline int lowbits(u128 v){            // necessary condition for a square, from the low 64 bits
  u64 lo = (u64)v; if(lo == 0) return 1; int z = __builtin_ctzll(lo); if(z & 1) return 0;
  return z > 60 || ((lo >> z) & 7) == 1; }
static inline int stage1(u128 v){
  if(!lowbits(v)) return 0;
  u64 a = (u64)v, b = (u64)(v >> 64), s = a + b; if(s < a) s++;   // v mod 2^64 - 1 (up to one more fold)
  if(s == ~0ULL) s = 0;
  return q255[s % 255] && q257[s % 257] && q641[s % 641] && q65537[s % 65537]; }
static inline int stage2(u128 v){
  const u64 M = (1ULL << 48) - 1; u64 s = (u64)(v & M) + (u64)((v >> 48) & M) + (u64)(v >> 96);
  s %= M; return q7[s % 7] && q13[s % 13] && q97[s % 97] && q241[s % 241] && q673[s % 673]; }
static inline int issq(u128 v){ if(!stage1(v) || !stage2(v)) return 0; u64 r = isqrt128(v); return (u128)r*r == v; }
static inline int exact(u128 v){ u64 r = isqrt128(v); return (u128)r*r == v; }  // no filter: used to check filters
typedef struct { u64 m, n, c; } Rat;
#define NP 16
static int cr(const void *x, const void *y){ const Rat *a = x, *b = y; if(a->m != b->m) return a->m < b->m ? -1 : 1; return a->n < b->n ? -1 : a->n > b->n; }
int main(int argc, char **argv){
  if(argc < 5){ fprintf(stderr, "usage: exc_search X Y k K [--exact] [--min2] [--lo=X0,Y0] [--near=FILE]\n"); return 2; }
  u64 X = strtoull(argv[1], 0, 10), Y = strtoull(argv[2], 0, 10), k = strtoull(argv[3], 0, 10), K = strtoull(argv[4], 0, 10);
  if(X < 1 || Y < 1 || X > 100000000ULL || Y > 100000000ULL || K < 1 || k >= K){ fprintf(stderr, "need 1 <= X, Y <= 10^8, 0 <= k < K\n"); return 2; }
  FILE *nf = 0; int ex = 0, min2 = 0; u64 X0 = 0, Y0 = 0;
  for(int a = 5; a < argc; a++){
    if(!strcmp(argv[a], "--exact")) ex = 1; else if(!strcmp(argv[a], "--min2")) min2 = 1;
    else if(!strncmp(argv[a], "--lo=", 5)){ if(sscanf(argv[a] + 5, "%llu,%llu", &X0, &Y0) != 2 || X0 > X || Y0 > Y){ fprintf(stderr, "bad --lo\n"); return 2; } }
    else if(!strncmp(argv[a], "--near=", 7)){ nf = fopen(argv[a] + 7, "w"); if(!nf){ fprintf(stderr, "cannot write %s\n", argv[a] + 7); return 2; } }
    else { fprintf(stderr, "unknown option %s\n", argv[a]); return 2; } }
  if(ex && (K != 1 || min2)){ fprintf(stderr, "--exact needs K = 1 and no --min2\n"); return 2; }
  mk(q255,255); mk(q257,257); mk(q641,641); mk(q65537,65537); mk(q7,7); mk(q13,13); mk(q97,97); mk(q241,241); mk(q673,673);
  u64 capA = X + 16, capB = Y + 16, na = 0, nb = 0;
  Rat *A = malloc(capA * sizeof(Rat)), *B = malloc(capB * sizeof(Rat)); if(!A || !B){ fprintf(stderr, "out of memory\n"); return 3; }
  A[na++] = (Rat){1, 0, 1};
  for(u64 p = 2; p*p <= 2*X + 2*X/5 + 4; p++) for(u64 q = 1; q < p; q++){
    if(((p - q) & 1) == 0 || gcd(p, q) != 1) continue;
    u64 a = p*p - q*q, b = 2*p*q; if(a > X || b > X) continue;
    if(na >= capA){ fprintf(stderr, "capacity\n"); return 3; }
    A[na++] = (Rat){a > b ? a : b, a > b ? b : a, p*p + q*q}; }
  B[nb++] = (Rat){1, 1, 1};
  for(u64 p = 2; p*p <= Y; p++) for(u64 q = 1; q < p; q++){
    if(((p - q) & 1) == 0 || gcd(p, q) != 1) continue;
    u64 a = p*p - q*q, b = 2*p*q; if(a + b > Y) continue;
    if(nb >= capB){ fprintf(stderr, "capacity\n"); return 3; }
    B[nb++] = (Rat){a + b, a > b ? a - b : b - a, p*p + q*q}; }
  qsort(A, na, sizeof(Rat), cr); qsort(B, nb, sizeof(Rat), cr);
  for(u64 i = 0; i < na; i++){ u64 m = A[i].m, n = A[i].n, c = A[i].c; if(m*m + n*n != c*c || gcd(m, n) != 1 || (i && !cr(&A[i-1], &A[i]))){ fprintf(stderr, "bad ratio list\n"); return 4; } }
  for(u64 j = 0; j < nb; j++){ u64 U = B[j].m, V = B[j].n, w = B[j].c; if(U*U + V*V != 2*w*w || gcd(U, V) != 1 || U < V || (j && !cr(&B[j-1], &B[j]))){ fprintf(stderr, "bad t list\n"); return 4; } }
  static const unsigned P[NP] = {19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83};
  unsigned short *I = malloc(na * NP * sizeof(unsigned short)); unsigned char *T = malloc(NP * 6889);
  if(!I || !T){ fprintf(stderr, "out of memory\n"); return 3; }
  for(u64 i = 0; i < na; i++) for(int r = 0; r < NP; r++) I[i*NP + r] = (unsigned short)((A[i].m % P[r]) * P[r] + A[i].n % P[r]);
  unsigned char *AB = malloc(NP * 6889); if(!AB){ fprintf(stderr, "out of memory\n"); return 3; }
  for(int r = 0; r < NP; r++) for(unsigned a = 0; a < P[r]; a++) for(unsigned b = 0; b < P[r]; b++) AB[r*6889 + a*P[r] + b] = a*b % P[r];
  u64 pairs = 0, hits = 0, deg = 0, passed = 0, hist[16] = {0};
  for(u64 j = k; j < nb; j += K){
    u64 U = B[j].m, V = B[j].n, w = B[j].c; int tdeg = (U == 1 && V == 1);
    // the tables: bit 0 F0, bit 1 F8, bit 2 L, bit 3 U4 is a square mod p, as a function of (m mod p, n mod p);
    // L = (m^2 + n^2) w^2 - 2mnUV and U4 = (m^2 + n^2) w^2 + 2mnUV, since e^2 = c^2 w^2 and c^2 = m^2 + n^2
    for(int r = 0; r < NP; r++){ unsigned p = P[r]; unsigned char sq[249]; memset(sq, 0, 3*p);
      for(unsigned x = 0; x < p; x++) sq[x*x % p] = sq[x*x % p + p] = sq[x*x % p + 2*p] = 1;
      u64 U2 = U % p * (U % p) % p, V2 = V % p * (V % p) % p, W2 = w % p * (w % p) % p, UV2 = 2 * (U % p) * (V % p) % p;
      unsigned char *t = T + r*6889; unsigned aV[83], aU[83], aW[83], muv[83];
      for(unsigned a = 0; a < p; a++){ u64 a2 = a*a % p; aV[a] = a2*V2 % p; aU[a] = a2*U2 % p; aW[a] = a2*W2 % p; muv[a] = a*UV2 % p; }
      const unsigned char *ab = AB + r*6889;
      for(unsigned a = 0; a < p; a++) for(unsigned b = 0; b < p; b++){
        unsigned c = aW[a] + aW[b], d = muv[ab[a*p + b]];
        t[a*p + b] = sq[aV[a] + aU[b]] | sq[aV[b] + aU[a]] << 1 | sq[c + p - d] << 2 | sq[c + d] << 3; } }
    u64 i0 = 0; if(U <= Y0) while(i0 < na && A[i0].m <= X0) i0++;   // A is sorted by m
    pairs += na - i0;
    for(u64 i = i0; i < na; i++){
      unsigned acc = 15;
      if(!ex){ const unsigned short *ix = I + i*NP;                       // four primes at a time, without branches
        for(int r = 0; r < NP; r += 4){
          acc &= T[r*6889 + ix[r]] & T[(r+1)*6889 + ix[r+1]] & T[(r+2)*6889 + ix[r+2]] & T[(r+3)*6889 + ix[r+3]];
          if(min2 ? !(acc & (acc - 1)) : !acc) break; }
        if(min2 && !(acc & (acc - 1))) acc = 0; }
      int d = tdeg || A[i].n == 0;
      if(!acc){ if(d){ fprintf(stderr, "filter error at a degenerate pair\n"); return 5; } hist[0]++; continue; }   // with --min2: 0 or 1 square
      passed++;
      u64 m = A[i].m, n = A[i].n, x0 = m*V, y0 = n*U, x8 = n*V, y8 = m*U;
      u128 F[4]; F[0] = (u128)x0*x0 + (u128)y0*y0; F[1] = (u128)x8*x8 + (u128)y8*y8;
      u128 e = (u128)A[i].c * w, e2 = e*e, q = (u128)2*m*n*U*V;          // 2 e^2 = (m^2 + n^2)(U^2 + V^2), e = c w
      F[2] = e2 - q; F[3] = e2 + q;
      unsigned pat = 0;
      for(int f = 0; f < 4; f++) if(acc >> f & 1 && (ex ? exact(F[f]) : issq(F[f]))) pat |= 1u << f;
      if(pat == 15){ hits++; if(d){ deg++; continue; }
        if(!exact(F[0]) || !exact(F[1]) || !exact(F[2]) || !exact(F[3])){ fprintf(stderr, "filter error\n"); return 5; }
        printf("HIT m=%llu n=%llu U=%llu V=%llu\n", m, n, U, V); fflush(stdout); }
      if(d){ fprintf(stderr, "a degenerate pair that is not a hit\n"); return 5; }
      hist[pat]++;
      if(__builtin_popcount(pat) == 3){ printf("NEAR missing=%s m=%llu n=%llu U=%llu V=%llu\n", pat == 14 ? "F0" : pat == 13 ? "F8" : pat == 11 ? "L" : "U", m, n, U, V); fflush(stdout); }
      if(nf && pat) fprintf(nf, "%u %llu %llu %llu %llu\n", pat, m, n, U, V);
    }
  }
  printf("X=%llu Y=%llu part=%llu/%llu ratios=%llu t=%llu (of the part: %llu) pairs=%llu filtered=%llu%s%s", X, Y, k, K, na, nb, (nb > k ? (nb - k + K - 1) / K : 0), pairs, passed, ex ? " (exact mode: no filter)" : "", min2 ? " (--min2: the counts 0 and 1 below are together, as 0)" : "");
  if(X0 || Y0) printf(" (--lo=%llu,%llu)", X0, Y0);
  printf("\n");
  printf("hits=%llu degenerate=%llu nondegenerate=%llu\n", hits, deg, hits - deg);
  printf("nondegenerate pairs by which of (F0, F8, L, U) are squares:");
  for(int c = 0; c <= 4; c++){ u64 tot = 0; for(unsigned p = 0; p < 16; p++) if(__builtin_popcount(p) == c) tot += hist[p];
    printf(" | %d: %llu", c, tot); for(unsigned p = 0; p < 16; p++) if(__builtin_popcount(p) == c && c > 0 && c < 4) printf(" %u%u%u%u:%llu", p & 1, p >> 1 & 1, p >> 2 & 1, p >> 3 & 1, hist[p]); }
  printf("\n");
  if(nf) fclose(nf);
  return 0; }
