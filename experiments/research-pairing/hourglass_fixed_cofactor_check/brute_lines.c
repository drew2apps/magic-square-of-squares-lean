/* Written by an AI model, not read by a person.
   Independent brute force for the review of FIXED_COFACTOR.md.  Uses NO Gaussian factorisation and nothing from
   hgm.py / hgfix.py / hgm_sweep.c.  For every M <= MMAX all of whose prime factors are 1 mod 4 (trial division),
   every q in {5,13,17,29,37,41} with q not dividing M and every l in 0..3 (l = 0 once, printed with q = 1), list
   all pairs u > v > 0 with u^2 + v^2 = (M q^l)^2, found by a direct two-pointer walk over the quarter circle
   (v goes up from 1, u goes down from e; about e steps).  All values fit in 64 bits: e <= 700*41^3 < 4.9e7,
   e^2 < 2.4e15.
   Output: one line per case:  M q l count u1 v1 u2 v2 ...
   Build: gcc -O2 -o brute_lines brute_lines.c     Run: ./brute_lines 700 > brute_lines.txt */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64;
static int eligible(u64 M){ if(M<2) return 0; u64 m=M; for(u64 p=2;p*p<=m;p++){ if(m%p==0){ if(p%4!=1) return 0; while(m%p==0) m/=p; } } if(m>1&&m%4!=1) return 0; return 1; }
static void lines(u64 M,u64 q,int l,u64 e){
  static u64 U[4096],V[4096]; int n=0; u64 e2=e*e; u64 u=e;
  for(u64 v=1;;v++){ while(u*u+v*v>e2) u--; if(u<=v) break; if(u*u+v*v==e2){ if(n>=4096){ fprintf(stderr,"too many\n"); exit(2);} U[n]=u; V[n]=v; n++; } }
  printf("%llu %llu %d %d",(unsigned long long)M,(unsigned long long)q,l,n);
  for(int i=0;i<n;i++) printf(" %llu %llu",(unsigned long long)U[i],(unsigned long long)V[i]);
  printf("\n");
}
int main(int argc,char**argv){
  u64 MMAX=argc>1?strtoull(argv[1],0,10):700; static const u64 Q[6]={5,13,17,29,37,41};
  for(u64 M=5;M<=MMAX;M++){ if(!eligible(M)) continue;
    lines(M,1,0,M);
    for(int i=0;i<6;i++){ u64 q=Q[i]; if(M%q==0) continue; u64 e=M; for(int l=1;l<=3;l++){ e*=q; lines(M,q,l,e); } } }
  return 0;
}
