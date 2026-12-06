// L4: seven-square configurations e^2, e^2 +- x1, e^2 +- x2, e^2 +- (x1 + x2) (three complete lines through the
// centre) with e = p^a or p^a q^b, p, q primes = 1 (mod 4). Written by an AI model; not read by a person.
// Experiment, not counted; nothing here changes the census.
//
// A line through the centre with deviation x: e^2 - x = s^2, e^2 + x = t^2, so 2 e^2 = s^2 + t^2 and x = (t^2 - s^2)/2.
// In Z[i], with p = pi pi' (pi = u + v i, u^2 + v^2 = p) and q = sg sg': s + t i = unit (1 + i) pi^k1 pi'^(2a - k1)
// sg^k2 sg'^(2b - k2), and (s + t i)^2 = +-2i z^2 gives x = +- Im(w), w = pi^(2 k1) pi'^(4a - 2 k1) sg^(2 k2)
// sg'^(4b - 2 k2). The index (k1, k2) and its mirror (2a - k1, 2b - k2) give x and -x; (a, b) gives x = 0. Distinct
// index classes {i, mirror(i)} give distinct |x| (|x| fixes {s^2, t^2}). The signed set D = { x(i) : i != (a, b) } is
// closed under negation, and three deviations with x1 + x2 = x3 exist iff u + v = w for some u, v, w in D. The relation
// is "nondegenerate" when the classes of u, v, w are pairwise distinct (three distinct |x|), "degenerate" otherwise.
//
// Arithmetic: residues mod M = 2^61 - 1. A residue relation, a residue collision inside one D, or a case-3 flag is a
// candidate only: every such centre is printed (CAND, DEG, COLL, CASE3) and l4_check.py decides it with exact integers.
// No relation that holds exactly can be missed: it holds mod M, and the classes are compared by index, not by residue.
// Modes:
//   one P A        e = p^a, every prime p = 1 (mod 4) below P, 1 <= a <= A, every (u, v) in D x D (unpruned).
//   plant P A      as one, but the set also holds the planted value x(0) + x(1) with an index of its own (a >= 2):
//                  a positive control of the relation finder; every centre with a >= 2 must print CAND.
//   two Q A B k K  e = p^a q^b, p < q < Q, 1 <= a <= A, 1 <= b <= B, every (u, v) in D x D (unpruned); only the
//                  prime pairs whose index j (q-major order) has j % K == k.
//   twop Q A B k K the same centres, pruned by the valuation lemma of NOTES_L4.md (relations with at most one deviation
//                  divisible by p and at most one by q; the others reduce to a smaller centre). With Pp = { k1 in
//                  {0, 2a} } (the deviations prime to p), Qq = { k2 in {0, 2b} }, Bo = Pp n Qq it tests
//                  u in Bo, v in Pp, u + v in Qq; u in Bo, v in Qq, u + v in Pp; and flags (CASE3) the centre when
//                  u + v = 0 mod p and mod q for u, v in Bo, v != -u (computed mod p and mod q directly).
//   twopplant ...  as twop, but Qq also holds the planted value u0 + v0 (u0 the first of Bo, v0 the second of Pp)
//                  with a class of its own: a positive control of the pruned finder; every centre must print CAND.
// Output: the candidate lines, then SUMMARY with the centres, the values, a checksum (the sum of x^2 over D, mod M,
// in modes one and two) that l4_brute.py recomputes by enumerating s, and the counts of each kind of candidate.
// Usage: l4_search one|plant P A | two|twop|twopplant Q A B k K
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
static const u64 M = (1ULL << 61) - 1;
static inline u64 md(u128 x){ u64 r = (u64)(x & M) + (u64)(x >> 61); r = (r & M) + (r >> 61); return r >= M ? r - M : r; }
static inline u64 ad(u64 a, u64 b){ u64 r = a + b; return r >= M ? r - M : r; }
static inline u64 sb(u64 a, u64 b){ return a >= b ? a - b : a + M - b; }
typedef struct { u64 r, i; } G;
static inline G gm(G x, G y){ G z = { sb(md((u128)x.r*y.r), md((u128)x.i*y.i)), ad(md((u128)x.r*y.i), md((u128)x.i*y.r)) }; return z; }
typedef struct { u64 r, i; } Gs;                          // a Gaussian integer mod a small odd modulus
static inline Gs gsm(Gs x, Gs y, u64 m){ Gs z = { (x.r*y.r % m + m - x.i*y.i % m) % m, (x.r*y.i + x.i*y.r) % m }; return z; }
static Gs gspow(Gs x, u64 e, u64 m){ Gs r = {1, 0}; while(e){ if(e & 1) r = gsm(r, x, m); x = gsm(x, x, m); e >>= 1; } return r; }

static int isprime(u64 n){ if(n < 2) return 0; for(u64 d = 2; d*d <= n; d++) if(n % d == 0) return 0; return 1; }
static u64 isq(u64 n){ u64 r = (u64)sqrtl((long double)n); while(r*r > n) r--; while((r+1)*(r+1) <= n) r++; return r; }
static void twosq(u64 p, u64 *u, u64 *v){                // p = u^2 + v^2, u > v > 0
  for(u64 a = 1; a*a < p; a++){ u64 b = isq(p - a*a); if(b*b == p - a*a && a > b){ *u = a; *v = b; return; } }
  fprintf(stderr, "no two squares %llu\n", p); exit(4); }

// hash map residue -> index, one per centre
#define HB 14
#define HS (1 << HB)
static u64 hk[HS]; static int hv[HS]; static unsigned hu[HS]; static unsigned hst = 1; static int hcoll;
static inline unsigned hh(u64 x){ return (unsigned)((x * 0x9E3779B97F4A7C15ULL) >> (64 - HB)); }
static inline void hput(u64 x, int idx){ unsigned h = hh(x); while(hu[h] == hst){ if(hk[h] == x){ if(hv[h] != idx) hcoll = 1; return; } h = (h + 1) & (HS - 1); }
  hu[h] = hst; hk[h] = x; hv[h] = idx; }
static inline int hget(u64 x){ unsigned h = hh(x); while(hu[h] == hst){ if(hk[h] == x) return hv[h]; h = (h + 1) & (HS - 1); } return -1; }
static inline void hreset(void){ hst++; hcoll = 0; }

static u64 P[100000]; static int np;
static G pw[2][4*64 + 4], pc[2][4*64 + 4];                // powers of pi, pi' (0) and sg, sg' (1)
static void powers(int s, u64 u, u64 v, int n){ G a = {u, v}, b = {u, M - v}; pw[s][0] = pc[s][0] = (G){1, 0};
  for(int j = 1; j <= n; j++){ pw[s][j] = gm(pw[s][j-1], a); pc[s][j] = gm(pc[s][j-1], b); } }
static u64 vals[8000]; static int idxs[8000];
static int MIR;                                            // mirror(i) = MIR - i for the packed index of the centre
static inline int cls(int i){ return i > MIR ? -1 : i < MIR - i ? i : MIR - i; }   // i > MIR: a planted value
static u64 centres, nvals, chk, ncand, ndeg, ncoll, ncase3;

// every (x, y) in vals x vals with vals[x] + vals[y] in the map; returns 1 nondegenerate, 2 degenerate only, 0 none
static int relfind(int n){ int res = 0;
  for(int x = 0; x < n; x++) for(int y = 0; y < n; y++){ int iw = hget(ad(vals[x], vals[y])); if(iw < 0) continue;
    int cu = cls(idxs[x]), cv = cls(idxs[y]), cw = cls(iw);
    if(cu != cv && cu != cw && cv != cw) return 1;
    res = 2; }
  return res; }

int main(int argc, char **argv){
  if(argc < 4){ fprintf(stderr, "usage: l4_search one|plant P A | two|twop|twopplant Q A B k K\n"); return 2; }
  const char *mode = argv[1]; u64 Q = strtoull(argv[2], 0, 10); int A = atoi(argv[3]), B = argc > 4 ? atoi(argv[4]) : 0;
  u64 k = argc > 6 ? strtoull(argv[5], 0, 10) : 0, K = argc > 6 ? strtoull(argv[6], 0, 10) : 1;
  int one = !strcmp(mode, "one"), plant = !strcmp(mode, "plant"), two = !strcmp(mode, "two"), twopplant = !strcmp(mode, "twopplant"), twop = !strcmp(mode, "twop") || twopplant;
  if(!(one || plant || two || twop) || A < 1 || A > 64 || ((two || twop) && (B < 1 || B > 64 || argc != 7)) || Q > 1300000 || K < 1 || k >= K){
    fprintf(stderr, "bad arguments\n"); return 2; }
  if(two && (2*A + 1) * (2*B + 1) > 4000){ fprintf(stderr, "two: (2A+1)(2B+1) <= 4000\n"); return 2; }
  for(u64 p = 5; p < Q; p += 4) if(isprime(p)) P[np++] = p;
  if(one || plant){
    for(int ip = 0; ip < np; ip++){ u64 p = P[ip], u, v; twosq(p, &u, &v); powers(0, u, v, 4*A);
      for(int a = 1; a <= A; a++){ int n = 0; centres++; hreset(); MIR = 2*a;
        for(int k1 = 0; k1 <= 2*a; k1++){ if(k1 == a) continue; G w = gm(pw[0][2*k1], pc[0][4*a - 2*k1]);
          vals[n] = w.i; idxs[n] = k1; hput(w.i, k1); n++; chk = ad(chk, md((u128)w.i*w.i)); }
        nvals += n;
        if(plant && a >= 2){ MIR = 4*a + 2; hput(ad(vals[0], vals[1]), 2*a + 1); }   // own class, outside 0..2a
        int coll = hcoll, r = relfind(n);
        if(coll){ ncoll++; printf("COLL one p=%llu a=%d\n", p, a); }
        if(r == 1){ ncand++; printf("CAND one p=%llu a=%d\n", p, a); }
        else if(r == 2){ ndeg++; printf("DEG one p=%llu a=%d\n", p, a); } } }
    printf("SUMMARY %s P=%llu A=%d primes=%d centres=%llu signed_values=%llu checksum=%llu cand=%llu deg=%llu coll=%llu\n",
           mode, Q, A, np, centres, nvals, chk, ncand, ndeg, ncoll);
    return 0; }
  u64 pairidx = 0, pairs = 0;
  for(int iq = 0; iq < np; iq++) for(int ip = 0; ip < iq; ip++, pairidx++){
    if(pairidx % K != k) continue;
    pairs++;
    u64 p = P[ip], q = P[iq], u, v, u2, v2; twosq(p, &u, &v); twosq(q, &u2, &v2); powers(0, u, v, 4*A); powers(1, u2, v2, 4*B);
    Gs pip = {u % p, v % p}, pip_c = {u % p, (p - v % p) % p}, piq = {u % q, v % q}, piq_c = {u % q, (q - v % q) % q};
    Gs sgp = {u2 % p, v2 % p}, sgp_c = {u2 % p, (p - v2 % p) % p}, sgq = {u2 % q, v2 % q}, sgq_c = {u2 % q, (q - v2 % q) % q};
    for(int a = 1; a <= A; a++) for(int b = 1; b <= B; b++){
      centres++; int W = 2*b + 1; MIR = 2*a*W + 2*b;      // index k1 W + k2; mirror (2a - k1) W + 2b - k2
      if(two){ int n = 0; hreset();
        for(int k1 = 0; k1 <= 2*a; k1++){ G x1 = gm(pw[0][2*k1], pc[0][4*a - 2*k1]);
          for(int k2 = 0; k2 <= 2*b; k2++){ if(k1 == a && k2 == b) continue; G w = gm(x1, gm(pw[1][2*k2], pc[1][4*b - 2*k2]));
            vals[n] = w.i; idxs[n] = k1*W + k2; hput(w.i, k1*W + k2); n++; chk = ad(chk, md((u128)w.i*w.i)); } }
        nvals += n; int coll = hcoll, r = relfind(n);
        if(coll){ ncoll++; printf("COLL two p=%llu q=%llu a=%d b=%d\n", p, q, a, b); }
        if(r == 1){ ncand++; printf("CAND two p=%llu q=%llu a=%d b=%d\n", p, q, a, b); }
        else if(r == 2){ ndeg++; printf("DEG two p=%llu q=%llu a=%d b=%d\n", p, q, a, b); }
        continue; }
      // pruned
      static u64 Pv[300], Qv[300], Bv[4]; static int Pi[300], Qi[300], Bi[4]; int npp = 0, nqq = 0, nbo = 0;
      for(int e1 = 0; e1 < 2; e1++){ int k1 = e1 ? 2*a : 0; G x1 = e1 ? pw[0][4*a] : pc[0][4*a];
        for(int k2 = 0; k2 <= 2*b; k2++){ G w = gm(x1, gm(pw[1][2*k2], pc[1][4*b - 2*k2]));
          Pv[npp] = w.i; Pi[npp] = k1*W + k2; npp++; if(k2 == 0 || k2 == 2*b){ Bv[nbo] = w.i; Bi[nbo] = k1*W + k2; nbo++; } } }
      for(int e2 = 0; e2 < 2; e2++){ int k2 = e2 ? 2*b : 0; G y1 = e2 ? pw[1][4*b] : pc[1][4*b];
        for(int k1 = 0; k1 <= 2*a; k1++){ G w = gm(gm(pw[0][2*k1], pc[0][4*a - 2*k1]), y1); Qv[nqq] = w.i; Qi[nqq] = k1*W + k2; nqq++; } }
      if(twopplant){ Qv[nqq] = ad(Bv[0], Pv[1]); Qi[nqq] = MIR + 1; nqq++; }
      nvals += npp + nqq;
      int r = 0, coll = 0;
      for(int pass = 0; pass < 2; pass++){
        u64 *Sv = pass ? Qv : Pv, *Tv = pass ? Pv : Qv; int *Si = pass ? Qi : Pi, *Ti = pass ? Pi : Qi; int ns = pass ? nqq : npp, nt = pass ? npp : nqq;
        hreset(); for(int x = 0; x < nt; x++) hput(Tv[x], Ti[x]); coll |= hcoll;
        for(int x = 0; x < nbo; x++) for(int y = 0; y < ns; y++){ int iw = hget(ad(Bv[x], Sv[y])); if(iw < 0) continue;
          int cu = cls(Bi[x]), cv = cls(Si[y]), cw = cls(iw); if(cu != cv && cu != cw && cv != cw) r = 1; else if(!r) r = 2; } }
      if(coll){ ncoll++; printf("COLL twop p=%llu q=%llu a=%d b=%d\n", p, q, a, b); }
      if(r == 1){ ncand++; printf("CAND twop p=%llu q=%llu a=%d b=%d\n", p, q, a, b); }
      else if(r == 2){ ndeg++; printf("DEG twop p=%llu q=%llu a=%d b=%d\n", p, q, a, b); }
      // case 3: u, v in Bo (index e1 2 + e2; mirror 3 - index), v != -u, u + v = 0 mod p and mod q
      { u64 rp[4], rq[4];
        for(int e1 = 0; e1 < 2; e1++) for(int e2 = 0; e2 < 2; e2++){
          Gs ap = gspow(e1 ? pip : pip_c, 4*a, p), bp = gspow(e2 ? sgp : sgp_c, 4*b, p);
          Gs aq = gspow(e1 ? piq : piq_c, 4*a, q), bq = gspow(e2 ? sgq : sgq_c, 4*b, q);
          rp[e1*2 + e2] = gsm(ap, bp, p).i; rq[e1*2 + e2] = gsm(aq, bq, q).i; }
        int flag = 0;
        for(int x = 0; x < 4; x++) for(int y = 0; y < 4; y++) if(y != 3 - x && (rp[x] + rp[y]) % p == 0 && (rq[x] + rq[y]) % q == 0) flag = 1;
        if(flag){ ncase3++; printf("CASE3 p=%llu q=%llu a=%d b=%d\n", p, q, a, b); } }
    } }
  printf("SUMMARY %s Q=%llu A=%d B=%d part=%llu/%llu primes=%d prime_pairs=%llu centres=%llu values=%llu checksum=%llu cand=%llu deg=%llu coll=%llu case3=%llu\n",
         mode, Q, A, B, k, K, np, pairs, centres, nvals, two ? chk : 0, ncand, ndeg, ncoll, ncase3);
  return 0; }
