/* Copied into the repository by the integrator (I14, run 14), unchanged apart from this line. Written by an AI model (z31), not read by a person. */
// z31: planted-relation harness for l4_search.c (sha256 c03a616e...). Written by an AI model (z31), not read by a person.
// The arithmetic, the hash map, relfind, the construction of Pp/Qq/Bo and the two-pass pruned search are copied
// verbatim from l4_search.c (lines 32-78, 122-127, 130-135, 113-115); only the planting loops around them are new.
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
static u64 Pv[300], Qv[300], Bv[4]; static int Pi[300], Qi[300], Bi[4]; static int npp, nqq, nbo;
static void build(int a, int b, int W){ npp = 0; nqq = 0; nbo = 0;
      for(int e1 = 0; e1 < 2; e1++){ int k1 = e1 ? 2*a : 0; G x1 = e1 ? pw[0][4*a] : pc[0][4*a];
        for(int k2 = 0; k2 <= 2*b; k2++){ G w = gm(x1, gm(pw[1][2*k2], pc[1][4*b - 2*k2]));
          Pv[npp] = w.i; Pi[npp] = k1*W + k2; npp++; if(k2 == 0 || k2 == 2*b){ Bv[nbo] = w.i; Bi[nbo] = k1*W + k2; nbo++; } } }
      for(int e2 = 0; e2 < 2; e2++){ int k2 = e2 ? 2*b : 0; G y1 = e2 ? pw[1][4*b] : pc[1][4*b];
        for(int k1 = 0; k1 <= 2*a; k1++){ G w = gm(gm(pw[0][2*k1], pc[0][4*a - 2*k1]), y1); Qv[nqq] = w.i; Qi[nqq] = k1*W + k2; nqq++; } }
}
static int search(int *collp){
      int r = 0, coll = 0;
      for(int pass = 0; pass < 2; pass++){
        u64 *Sv = pass ? Qv : Pv, *Tv = pass ? Pv : Qv; int *Si = pass ? Qi : Pi, *Ti = pass ? Pi : Qi; int ns = pass ? nqq : npp, nt = pass ? npp : nqq;
        hreset(); for(int x = 0; x < nt; x++) hput(Tv[x], Ti[x]); coll |= hcoll;
        for(int x = 0; x < nbo; x++) for(int y = 0; y < ns; y++){ int iw = hget(ad(Bv[x], Sv[y])); if(iw < 0) continue;
          int cu = cls(Bi[x]), cv = cls(Si[y]), cw = cls(iw); if(cu != cv && cu != cw && cv != cw) r = 1; else if(!r) r = 2; } }
  *collp = coll; return r; }
static u64 sPv[300], sQv[300]; static int sPi[300], sQi[300]; static int snpp, snqq;
static void save(void){ memcpy(sPv, Pv, sizeof Pv); memcpy(sQv, Qv, sizeof Qv); memcpy(sPi, Pi, sizeof Pi); memcpy(sQi, Qi, sizeof Qi); snpp = npp; snqq = nqq; }
static void restore(void){ memcpy(Pv, sPv, sizeof Pv); memcpy(Qv, sQv, sizeof Qv); memcpy(Pi, sPi, sizeof Pi); memcpy(Qi, sQi, sizeof Qi); npp = snpp; nqq = snqq; }
static u64 tot[8], bad[8], base_bad, collbad;
int main(int argc, char **argv){
  const char *mode = argv[1]; u64 Q = strtoull(argv[2], 0, 10); int A = atoi(argv[3]), B = atoi(argv[4]);
  for(u64 p = 5; p < Q; p += 4) if(isprime(p)) P[np++] = p;
  u64 centres = 0;
  for(int iq = 0; iq < np; iq++) for(int ip = 0; ip < iq; ip++){
    u64 p = P[ip], q = P[iq], u, v, u2, v2; twosq(p, &u, &v); twosq(q, &u2, &v2); powers(0, u, v, 4*A); powers(1, u2, v2, 4*B);
    for(int a = 1; a <= A; a++) for(int b = 1; b <= B; b++){
      centres++; int W = 2*b + 1; MIR = 2*a*W + 2*b;
      if(!strcmp(mode, "twop")){
        build(a, b, W); int coll, r = search(&coll); if(r || coll) base_bad++;
        save();
        for(int pass = 0; pass < 2; pass++) for(int x = 0; x < 4; x++){
          int ns = pass ? snqq : snpp, nt = pass ? snpp : snqq;
          for(int y = 0; y < ns; y++){
            u64 Sy = pass ? sQv[y] : sPv[y]; int Siy = pass ? sQi[y] : sPi[y];
            u64 pv = ad(Bv[x], Sy); int cu = cls(Bi[x]), cv = cls(Siy);
            // kinds: 0 new class; 1 index of u; 2 index of v; 3 index = mirror of u; 4.. overwrite T[z]
            for(int kind = 0; kind < 4 + nt; kind++){
              restore(); u64 *Tv = pass ? Pv : Qv; int *Ti = pass ? Pi : Qi; int *ntp = pass ? &npp : &nqq; int cw;
              if(kind < 4){ int idx = kind == 0 ? MIR + 1 : kind == 1 ? Bi[x] : kind == 2 ? Siy : MIR - Bi[x];
                Tv[*ntp] = pv; Ti[*ntp] = idx; (*ntp)++; cw = cls(idx); }
              else { int z = kind - 4; Tv[z] = pv; cw = cls(Ti[z]); }
              int exp = (cu != cv && cu != cw && cv != cw) ? 1 : 2;
              if(pv == 0) exp = (cu != cv && cu != cw && cv != cw) ? 1 : 2;   // v = -u: planted 0, same rule
              int kk = kind < 4 ? kind : 4 + pass;   // tally by kind (overwrite split by pass)
              int c2, got = search(&c2);
              tot[kk]++; if(got != exp) bad[kk]++; if(c2 && kind < 4) collbad++;
            } } }
        restore();
        // case 3: the flag loop of l4_search.c lines 145-146, on residues forced to satisfy u + v = 0 mod p, q
        { u64 rp[4], rq[4];
          for(int x = 0; x < 4; x++) for(int y = 0; y < 4; y++){
            for(int i = 0; i < 4; i++){ rp[i] = 1 + i; rq[i] = 2 + i; }      // generic residues, no flag
            int flag0 = 0; for(int xx = 0; xx < 4; xx++) for(int yy = 0; yy < 4; yy++) if(yy != 3 - xx && (rp[xx] + rp[yy]) % p == 0 && (rq[xx] + rq[yy]) % q == 0) flag0 = 1;
            if(x != y){ rp[y] = (p - rp[x] % p) % p; rq[y] = (q - rq[x] % q) % q; }
            int flag = 0;
            for(int xx = 0; xx < 4; xx++) for(int yy = 0; yy < 4; yy++) if(yy != 3 - xx && (rp[xx] + rp[yy]) % p == 0 && (rq[xx] + rq[yy]) % q == 0) flag = 1;
            int exp = (x != y && y != 3 - x) ? 1 : 0;
            tot[6]++; if(flag != exp || flag0) bad[6]++; } }
      } else { // mode two: relfind with planted sums
        int n = 0; hreset();
        for(int k1 = 0; k1 <= 2*a; k1++){ G x1 = gm(pw[0][2*k1], pc[0][4*a - 2*k1]);
          for(int k2 = 0; k2 <= 2*b; k2++){ if(k1 == a && k2 == b) continue; G w = gm(x1, gm(pw[1][2*k2], pc[1][4*b - 2*k2]));
            vals[n] = w.i; idxs[n] = k1*W + k2; hput(w.i, k1*W + k2); n++; chk = ad(chk, md((u128)w.i*w.i)); } }
        if(hcoll || relfind(n)) base_bad++;
        static u64 sv[8000]; memcpy(sv, vals, sizeof(u64) * n);
        for(int x = 0; x < n; x++) for(int y = 0; y < n; y++){
          u64 pv = ad(sv[x], sv[y]); int cu = cls(idxs[x]), cv = cls(idxs[y]);
          for(int kind = 0; kind < 2 + n; kind++){
            if(kind >= 2 && ((kind - 2 != (x * 7 + y * 3) % n && kind - 2 != n - 1 - x && kind - 2 != (y + 1) % n) || kind - 2 == x || kind - 2 == y)) continue;   // a sample of z, never x or y (overwriting a summand removes the relation)
            memcpy(vals, sv, sizeof(u64) * n); hreset(); int cw;
            if(kind < 2){ for(int i = 0; i < n; i++) hput(vals[i], idxs[i]); int idx = kind == 0 ? MIR + 1 : idxs[x]; hput(pv, idx); cw = cls(idx); }
            else { int z = kind - 2; vals[z] = pv; for(int i = 0; i < n; i++) hput(vals[i], idxs[i]); cw = cls(idxs[z]); }
            int exp = (cu != cv && cu != cw && cv != cw) ? 1 : 2;
            int got = relfind(n); int kk = kind < 2 ? kind : 2;
            // overwriting vals[z] also changes the summands: a relation pv + vals[y'] could appear only by residue chance
            tot[kk]++; if(got != exp && !(kind >= 2 && got == 1)) bad[kk]++;
          } }
        memcpy(vals, sv, sizeof(u64) * n);
      }
    } }
  printf("z31 plant %s Q=%llu A=%d B=%d centres=%llu baseline_nonzero=%llu planted_coll=%llu\n", mode, Q, A, B, centres, base_bad, collbad);
  const char *names[8] = {"new-class", "class-of-u", "class-of-v", "mirror-of-u", "overwrite(pass0)", "overwrite(pass1)", "case3-flag", ""};
  if(!strcmp(mode, "two")){ names[0] = "new-class"; names[1] = "class-of-u"; names[2] = "overwrite"; }
  for(int k = 0; k < 7; k++) if(tot[k]) printf("  %-18s plants %llu  wrong %llu\n", names[k], tot[k], bad[k]);
  return 0; }
