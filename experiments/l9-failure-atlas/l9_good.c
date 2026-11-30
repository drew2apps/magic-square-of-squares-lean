/* L9 (round 18): the good primes at which tau+ = (2,1,1,7) and tau- = (2,1,14,2) fail, for every coprime non-degenerate
   ratio m/n, 1 <= n < m <= B, with 4 | m and 25 | m^2 + n^2.  Written by an AI model, not read by a person.
   Experiment (tier D), not counted; nothing here changes the census.
   Good primes: odd p != 7 not dividing m n (m - n)(m + n)(m^2 + n^2)(m^8 + 14 m^4 n^4 + n^8), with p <= 67583 for
   p = 1 (mod 4) and p <= 1153 for p = 3 (mod 4) (above these every good prime allows every tuple: the Hasse-Weil window
   of GOOD_PRIME.md section 1, quoted).  (7 carries the support condition of both tuples; it is left to l9_bad.py with
   the bad primes and is tested there by the repository's exact local test.)
   The test is good_model.allowed_masks (p = 1 mod 4) and good_model.all_or_nothing (p = 3 mod 4) of
   research-pairing/good_prime_mechanism/good_model.py, re-implemented: an enumeration of P^1(F_p) over the eight
   linear forms (p = 1 mod 4) or the four norm forms (p = 3 mod 4) of good_model.forms(m, n) (homogeneous, so (m, n) is
   used in place of (r, 1)).  In mode "run" the scan stops as soon as both tuples are seen to be allowed.
   Output (mode run): "G m n T p" for each failure (T = + or -), then a COUNTS line.
   Mode check K: K ratios (fixed seed) x every good prime p <= 1153: "M m n p mask" with the full 16-bit allowed mask
   (p = 1 mod 4) or "A m n p 0/1" (p = 3 mod 4), and an internal comparison of the early-exit scan with the full one.
   usage: l9_good run B PART NPARTS      l9_good check B K        Build: gcc -O2 -Wall -o l9_good l9_good.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef int64_t i64; typedef uint64_t u64;
static u64 gcdu(u64 a, u64 b){ while(b){ u64 t=a%b; a=b; b=t; } return a; }
static u64 isq(u64 x){ u64 r=0; while((r+1)*(r+1)<=x) r++; return r; }
static int isqrt_exact(u64 x){ u64 lo=0, hi=1ULL<<32; while(lo<hi){ u64 md=(lo+hi+1)/2; if(md*md<=x) lo=md; else hi=md-1; } return lo*lo==x; }
static i64 pm(i64 x, i64 p){ x%=p; return x<0?x+p:x; }
static i64 powm(i64 a, i64 e, i64 p){ i64 r=1; a=pm(a,p); while(e){ if(e&1) r=r*a%p; a=a*a%p; e>>=1; } return r; }
static int leg(i64 d, i64 p){ return powm(d,(p-1)/2,p)==1?0:1; }      /* 0 = square (the repository's convention) */
static unsigned char *chi;                                            /* 0 nonzero square, 1 non-square, 2 zero */
static void mkchi(i64 p){ memset(chi,1,p); chi[0]=2; for(i64 x=1;x<p;x++) chi[x*x%p]=0; }
/* the four forms (alpha, beta), gamma = alpha u + beta v, as good_model.forms(m, n) */
static void forms(i64 m, i64 n, i64 F[4][4]){            /* F[j] = {al.re, al.im, be.re, be.im} */
  i64 t[4][4]={{0,n,m,0},{0,-m,n,0},{m+n,m-n,-n-m,m-n},{m-n,m+n,n-m,n+m}}; memcpy(F,t,sizeof t); }
/* p = 1 (mod 4): full allowed mask, or early exit (returns bit0: tau+ allowed, bit1: tau- allowed) */
static unsigned scan1(i64 m, i64 n, i64 p, i64 iota, int tp, int tm, int full, unsigned *maskout){
  i64 F[4][4]; forms(pm(m,p),pm(n,p),F); i64 A[8], Bv[8];
  for(int j=0;j<4;j++) for(int s=0;s<2;s++){ i64 sg=s?p-iota:iota;
    A[2*j+s]=pm(F[j][0]+sg*pm(F[j][1],p)%p,p); Bv[2*j+s]=pm(F[j][2]+sg*pm(F[j][3],p)%p,p); }
  i64 val[8]; for(int k=0;k<8;k++) val[k]=Bv[k];          /* u = 0, v = 1 */
  unsigned mask=0, got=0;
  for(i64 u=0;u<=p;u++){
    if(u==p) for(int k=0;k<8;k++) val[k]=A[k];               /* the point (1, 0) */
    int ok=1, code=0;
    for(int j=0;j<4;j++){ int c0=chi[val[2*j]], c1=chi[val[2*j+1]];
      if(c0==2&&c1==2){ fprintf(stderr,"both components zero m=%lld n=%lld p=%lld\n",(long long)m,(long long)n,(long long)p); exit(3); }
      if(!(c0==c1||(c0==2)^(c1==2))){ ok=0; break; }
      code|=(c0==2?c1:c0)<<j; }
    if(ok){ mask|=(1u<<code)|(1u<<(code^15));
      if(!full){ if(code==tp||(code^15)==tp) got|=1; if(code==tm||(code^15)==tm) got|=2; if(got==3) return 3; } }
    if(u<p) for(int k=0;k<8;k++){ val[k]+=A[k]; if(val[k]>=p) val[k]-=p; }
  }
  if(maskout) *maskout=mask;
  return ((mask>>tp)&1)|(((mask>>tm)&1)<<1);
}
/* p = 3 (mod 4): 1 iff some point has the four norms nonzero squares */
static int scan3(i64 m, i64 n, i64 p){
  i64 F[4][4]; forms(pm(m,p),pm(n,p),F);
  for(i64 u=0;u<=p;u++){ i64 uu=u<p?u:1, vv=u<p?1:0; int ok=1;
    for(int j=0;j<4&&ok;j++){ i64 x=pm(F[j][0]*uu+F[j][2]*vv,p), y=pm(F[j][1]*uu+F[j][3]*vv,p); if(chi[(x*x+y*y)%p]!=0) ok=0; }
    if(ok) return 1; }
  return 0;
}
static int good(i64 m, i64 n, i64 p){
  i64 a=pm(m,p), b=pm(n,p); if(!a||!b||a==b||(a+b)%p==0||(a*a+b*b)%p==0) return 0;
  i64 a4=a*a%p*a%p*a%p, b4=b*b%p*b%p*b%p; if((a4*a4%p+14*a4%p*b4%p+b4*b4%p)%p==0) return 0; return 1;
}
static i64 *RM,*RN; static long NR;
static void ratios(i64 B){
  long cap=1<<20; RM=malloc(cap*8); RN=malloc(cap*8); NR=0;
  for(i64 m=4;m<=B;m+=4) for(i64 n=1;n<m;n++){
    u64 C=(u64)(m*m+n*n); if(C%25||gcdu(m,n)!=1) continue;
    if(isqrt_exact(C)||isqrt_exact(2*C)) continue;          /* degenerate: m^2 + n^2 a square or twice a square */
    if(NR==cap){ cap*=2; RM=realloc(RM,cap*8); RN=realloc(RN,cap*8); }
    RM[NR]=m; RN[NR]=n; NR++; }
}
int main(int argc, char **argv){
  if(argc<4){ fprintf(stderr,"usage: l9_good run B PART NPARTS | check B K\n"); return 1; }
  int check=!strcmp(argv[1],"check"); i64 B=atoll(argv[2]);
  ratios(B); chi=malloc(70000);
  long lo=0, hi=NR; long K=0;
  if(!check){ int part=atoi(argv[3]), np=atoi(argv[4]); lo=NR*part/np; hi=NR*(part+1)/np; }
  else K=atol(argv[3]);
  long *sel=NULL; long ns=hi-lo;
  if(check){ sel=malloc(K*sizeof(long)); u64 x=20261129; for(long i=0;i<K;i++){ x=x*6364136223846793005ULL+1442695040888963407ULL; sel[i]=(long)((x>>33)%NR); } ns=K; }
  i64 PMAX=check?1153:67583; char *isc=calloc(PMAX+1,1);
  u64 pairs1=0, pairs3=0, fail[2]={0,0}, mism=0;
  for(i64 p=11;p<=PMAX;p++){
    int pr=1; for(i64 d=2;d*d<=p;d++) if(p%d==0){ pr=0; break; } if(!pr) continue;
    if(p%4==3&&p>1153) continue;
    mkchi(p); i64 iota=0; if(p%4==1){ for(i64 g=2;;g++){ i64 x=powm(g,(p-1)/4,p); if(x*x%p==p-1){ iota=x; break; } } }
    int tp=leg(2,p)|(leg(7,p)<<3), tm=leg(2,p)|(leg(14,p)<<2)|(leg(2,p)<<3);
    for(long ii=0;ii<ns;ii++){ long i=check?sel[ii]:lo+ii; i64 m=RM[i], n=RN[i];
      if(!good(m,n,p)) continue;
      if(p%4==1){ pairs1++; unsigned mask=0; unsigned r=scan1(m,n,p,iota,tp,tm,check,&mask);
        if(check){ printf("M %lld %lld %lld %u\n",(long long)m,(long long)n,(long long)p,mask);
          unsigned r2=scan1(m,n,p,iota,tp,tm,0,NULL); if(r2!=r) mism++; }
        else { if(!(r&1)){ fail[0]++; printf("G %lld %lld + %lld\n",(long long)m,(long long)n,(long long)p); }
               if(!(r&2)){ fail[1]++; printf("G %lld %lld - %lld\n",(long long)m,(long long)n,(long long)p); } } }
      else { pairs3++; int a=scan3(m,n,p);
        if(check) printf("A %lld %lld %lld %d\n",(long long)m,(long long)n,(long long)p,a);
        else if(!a){ fail[0]++; fail[1]++; printf("G %lld %lld + %lld\nG %lld %lld - %lld\n",(long long)m,(long long)n,(long long)p,(long long)m,(long long)n,(long long)p); } }
    }
  }
  printf("COUNTS B=%lld ratios_all=%ld part_ratios=%ld good_pairs_1mod4=%llu good_pairs_3mod4=%llu fail_plus=%llu fail_minus=%llu early_vs_full_mismatch=%llu\n",
    (long long)B,NR,ns,(unsigned long long)pairs1,(unsigned long long)pairs3,(unsigned long long)fail[0],(unsigned long long)fail[1],(unsigned long long)mism);
  (void)isc; (void)isq; return 0;
}
