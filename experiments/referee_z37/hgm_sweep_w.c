/* z37: weighted copy of hgm_sweep.c for event-path tests (weights DW, DW, NW). */
/* Written by an AI model, not read by a person.
   Fast version of hgm.solve_M (same algorithm, see hgm.py): for every cofactor M in (lo, hi] whose prime factors are all
   1 mod 4, steps A and B and the centre-only case l = 0.  Prints one line per event that needs exact follow-up
   (A4: fourth-power norm in step A; B: norm of the primitive part a power q^(4n) in step B; C0: relation at l = 0)
   and a final line of counters.  Exact integer arithmetic (64 and 128 bit).  Ranges, for M <= hi <= 10^7:
     |w| <= M and |W| <= M^2 <= 10^14; |H|, |H'| <= 3 M^2 (signed 64 bit);  N(f) <= 4 M^2 <= 4*10^14 (64 bit);
     trial primes pr with pr^3 <= about 4 M^2 (64 bit);  q <= 2 M, sigma = a + bi with |a|, |b| <= sqrt(2M);
     products in rot() are <= 4 M^3 <= 4*10^21 and norms of primitive parts <= 18 M^4 <= 1.8*10^29 < 2^127 (128 bit).
   Do not run with hi > 10^7 without redoing this count.
   Build: gcc -O2 -o hgm_sweep hgm_sweep.c -lm      Run: ./hgm_sweep lo hi   */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
typedef __int128 i128; typedef unsigned __int128 u128; typedef int64_t i64; typedef uint64_t u64;
typedef struct { i64 re, im; } G;

static u64 gcd64(u64 a, u64 b){ while(b){ u64 t=a%b; a=b; b=t; } return a; }
static u64 mulmod(u64 a,u64 b,u64 m){ return (u64)((u128)a*b%m); }
static u64 powmod(u64 a,u64 e,u64 m){ u64 r=1; a%=m; while(e){ if(e&1) r=mulmod(r,a,m); a=mulmod(a,a,m); e>>=1; } return r; }
static u64 isqrt64(u64 n){ u64 r=(u64)sqrtl((long double)n); while(r*r>n) r--; while((r+1)*(r+1)<=n) r++; return r; }
/* Gaussian prime a+bi, a>b>0, a^2+b^2=p, p prime = 1 mod 4 */
static void gprime(u64 p, i64 *a, i64 *b){
  u64 x=0; for(u64 g=2;;g++){ x=powmod(g,(p-1)/4,p); if(mulmod(x,x,p)==p-1) break; }
  u64 r0=p, r1=x; while(r1*r1>p){ u64 t=r0%r1; r0=r1; r1=t; }
  u64 c=isqrt64(p-r1*r1); if(r1*r1+c*c!=p){ fprintf(stderr,"cornacchia failed %llu\n",(unsigned long long)p); exit(2); }
  if(r1>c){ *a=(i64)r1; *b=(i64)c; } else { *a=(i64)c; *b=(i64)r1; }
}
static i64 DW=1, NW=1;
static int *spf; static u64 *smallpr; static int nsmall;
#define MAXT 4096
static G w[MAXT], W[MAXT]; static int T;
static u64 c_M=0,c_tau=0,c_triples=0,c_fourth=0,c_pairs=0,c_cand=0,c_tests=0,c_flag=0,c_zero=0,c_pairs0=0,c_sol0=0,c_vsum=0,c_pure=0; static int maxT=0;

static int is_fourth(u128 N, u64 *root){
  int m16=(int)(N%16); if(m16!=0&&m16!=1) return 0;
  int m5=(int)(N%5); if(m5!=0&&m5!=1) return 0;
  int m13=(int)(N%13); if(!(m13==0||m13==1||m13==3||m13==9)) return 0;
  long double x=sqrtl(sqrtl((long double)N)); u64 r=(u64)x; if(r>2) r-=2; else r=0;
  for(;;r++){ u128 q=(u128)r*r; q=q*q; if(q==N){ *root=r; return 1; } if(q>N) return 0; }
}
static int cmpu64(const void*a,const void*b){ u64 x=*(const u64*)a,y=*(const u64*)b; return x<y?-1:x>y; }

/* base <- base * (sg / conj sg): exact division by q, returns 0 if not divisible */
static int rot(G *base, i64 a, i64 b, i64 q){
  i128 x=(i128)base->re*a-(i128)base->im*b, y=(i128)base->re*b+(i128)base->im*a;   /* base*sg */
  i128 x2=x*a-y*b, y2=x*b+y*a;                                                      /* *sg again */
  if(x2%q||y2%q) return 0;
  base->re=(i64)(x2/q); base->im=(i64)(y2/q); return 1;
}
static void do_M(u64 M){
  /* factor M, build w */
  u64 m=M; T=1; w[0].re=1; w[0].im=0;
  while(m>1){ u64 r=spf[m]; int k=0; while(m%r==0){ m/=r; k++; }
    i64 a,b; gprime(r,&a,&b);
    /* powers rho^e conj(rho)^(2k-e), e = 0..2k */
    static G pw[64]; G cur; cur.re=1; cur.im=0; for(int e=0;e<2*k;e++){ i64 x=cur.re*a+cur.im*b, y=-cur.re*b+cur.im*a; cur.re=x; cur.im=y; } /* conj(rho)^(2k) */
    pw[0]=cur;
    for(int e=1;e<=2*k;e++){ /* multiply by rho/conj(rho) = rho^2 / r */
      i128 x=(i128)pw[e-1].re*a-(i128)pw[e-1].im*b, y=(i128)pw[e-1].re*b+(i128)pw[e-1].im*a;
      i128 x2=x*a-y*b, y2=x*b+y*a; pw[e].re=(i64)(x2/(i64)r); pw[e].im=(i64)(y2/(i64)r); }
    int T0=T; if(T0*(2*k+1)>MAXT){ fprintf(stderr,"MAXT too small\n"); exit(2); }
    static G tmp[MAXT]; memcpy(tmp,w,sizeof(G)*T0); T=0;
    for(int i=0;i<T0;i++) for(int e=0;e<=2*k;e++){ w[T].re=tmp[i].re*pw[e].re-tmp[i].im*pw[e].im; w[T].im=tmp[i].re*pw[e].im+tmp[i].im*pw[e].re; T++; }
  }
  for(int i=0;i<T;i++){ i64 x=w[i].re*w[i].re-w[i].im*w[i].im, y=2*w[i].re*w[i].im;
    if(!(x>0||(x==0&&y>0))){ i64 t=w[i].re; w[i].re=-w[i].im; w[i].im=t; x=-x; y=-y; }
    W[i].re=x; W[i].im=y; }
  c_M++; c_tau+=T; if(T>maxT) maxT=T;
  /* l = 0 */
  { static u64 X[MAXT]; int nx=0; for(int i=0;i<T;i++) if(W[i].im!=0) X[nx++]=(u64)llabs(W[i].im);
    qsort(X,nx,sizeof(u64),cmpu64); int d=0; for(int i=0;i<nx;i++) if(d==0||X[d-1]!=X[i]) X[d++]=X[i]; nx=d;
    for(int a=0;a<nx;a++) for(int b=a+1;b<nx;b++) for(int sg=1;sg>=-1;sg-=2){ c_pairs0++; i64 t=(i64)DW*((i64)X[b]+sg*(i64)X[a]); if(t<0) t=-t;
      if(t%NW) continue; u64 s=(u64)(t/NW); if(s==X[a]||s==X[b]) continue;
      if(bsearch(&s,X,nx,sizeof(u64),cmpu64)){ c_sol0++; printf("C0 %llu %llu %llu %d %llu\n",(unsigned long long)M,(unsigned long long)X[a],(unsigned long long)X[b],sg,(unsigned long long)s); } } }
  /* step A */
  for(int i0=0;i0<T;i0++) for(int j0=i0+1;j0<T;j0++) for(int k0=j0+1;k0<T;k0++) for(int pp=0;pp<3;pp++) for(int s2=1;s2>=-1;s2-=2) for(int s3=1;s3>=-1;s3-=2){
    int i=i0,j=j0,k=k0; if(pp==1){ j=k0; k=j0; } else if(pp==2){ i=j0; j=k0; k=i0; }
    c_triples++;
    i64 hr=DW*(W[i].re+s2*W[j].re)+NW*s3*W[k].re, hi=DW*(W[i].im+s2*W[j].im)+NW*s3*W[k].im;
    if(hi==0){ if(hr==0) c_zero++; continue; }
    u64 g=gcd64((u64)llabs(hr),(u64)llabs(hi)); i64 xr=hr/(i64)g, xi=hi/(i64)g;
    u128 N=(u128)((i128)xr*xr)+(u128)((i128)xi*xi); if(N==1) continue;
    u64 root; if(is_fourth(N,&root)){ c_fourth++;
      if(gcd64(root,M)==1) printf("A4 %llu %lld %lld %lld %lld %lld %lld %d %d %llu\n",(unsigned long long)M,(long long)W[i].re,(long long)W[i].im,(long long)W[j].re,(long long)W[j].im,(long long)W[k].re,(long long)W[k].im,s2,s3,(unsigned long long)root); }
  }
  /* step B */
  for(int i=0;i<T;i++) for(int j=i+1;j<T;j++) for(int s=1;s>=-1;s-=2){
    c_pairs++;
    G kap; kap.re=W[i].re+s*W[j].re; kap.im=W[i].im+s*W[j].im;
    G uw; if(s==-1){ uw=w[j]; } else { uw.re=-w[j].im; uw.im=w[j].re; }
    u64 qs[64]; int nq=0;
    for(int sgn=1;sgn>=-1;sgn-=2){
      i64 fr=w[i].re+sgn*uw.re, fi=w[i].im+sgn*uw.im; u64 n=(u64)((i128)fr*fr+(i128)fi*fi);
      if(n<25) continue;
      for(int t=0;t<nsmall;t++){ u64 pr=smallpr[t]; if(pr*pr*pr>n) break;
        if(n%pr==0){ int e=0; while(n%pr==0){ n/=pr; e++; } if(e>=2&&pr%4==1&&M%pr!=0){ int f=0; for(int z=0;z<nq;z++) if(qs[z]==pr) f=1; if(!f) qs[nq++]=pr; } } }
      if(n>1){ u64 r=isqrt64(n); if(r*r==n&&r%4==1&&M%r!=0){ int f=0; for(int z=0;z<nq;z++) if(qs[z]==r) f=1; if(!f) qs[nq++]=r; } }
    }
    for(int z=0;z<nq;z++){ u64 q=qs[z]; c_cand++; i64 a,b; gprime(q,&a,&b);
      for(int orient=0;orient<2;orient++){ i64 bb=orient?-b:b; G base=kap; int h=0;
        for(;;){ h++; if(!rot(&base,a,bb,(i64)q)) break; if(!rot(&base,a,bb,(i64)q)) break;   /* conj(sigma)^(2h) does not divide kappa */
          for(int t=0;t<T;t++) for(int e3=1;e3>=-1;e3-=2){ c_tests++;
            i64 hr=DW*base.re+e3*NW*W[t].re, hi=DW*base.im+e3*NW*W[t].im;
            if(hr==0&&hi==0){ c_zero++; continue; }
            u64 g=gcd64((u64)llabs(hr),(u64)llabs(hi)); i64 xr=hr/(i64)g, xi=hi/(i64)g;
            u128 N=(u128)((i128)xr*xr)+(u128)((i128)xi*xi); int v=0; while(N%q==0){ N/=q; v++; }
            c_vsum+=v; if(N==1) c_pure++;
            if(N!=1||v%4) continue;
            if(v==0&&W[t].im==0) continue;
            c_flag++;
            printf("B %llu %lld %lld %lld %lld %d %llu %lld %lld %d %lld %lld %d %d\n",(unsigned long long)M,(long long)W[i].re,(long long)W[i].im,(long long)W[j].re,(long long)W[j].im,s,(unsigned long long)q,(long long)a,(long long)bb,h,(long long)W[t].re,(long long)W[t].im,e3,v);
          } } } }
  }
}
int main(int argc,char**argv){
  if(argc<3){ fprintf(stderr,"usage: hgm_sweep lo hi\n"); return 1; }
  u64 lo=strtoull(argv[1],0,10), hi=strtoull(argv[2],0,10); if(argc>4){ DW=atoll(argv[3]); NW=atoll(argv[4]); }
  spf=calloc(hi+1,sizeof(int)); for(u64 i=2;i<=hi;i++) if(!spf[i]) for(u64 j=i;j<=hi;j+=i) if(!spf[j]) spf[j]=(int)i;
  u64 lim=(u64)cbrtl(4.0L*(long double)hi*(long double)hi)+10; char *sv=calloc(lim+1,1); smallpr=malloc(sizeof(u64)*(lim/2+10)); nsmall=0;
  for(u64 i=2;i<=lim;i++){ if(!sv[i]){ smallpr[nsmall++]=i; for(u64 j=i*i;j<=lim;j+=i) sv[j]=1; } }
  for(u64 M=(lo<4?5:lo+1);M<=hi;M++){ u64 m=M; int ok=1; while(m>1){ if(spf[m]%4!=1){ ok=0; break; } m/=spf[m]; } if(ok) do_M(M); }
  printf("COUNTERS lo=%llu hi=%llu M=%llu tau=%llu maxtau=%d pairs0=%llu sol0=%llu triples=%llu fourth=%llu pairs=%llu cand=%llu testsB=%llu flagged=%llu zero=%llu vsum=%llu pure=%llu\n",
    (unsigned long long)lo,(unsigned long long)hi,(unsigned long long)c_M,(unsigned long long)c_tau,maxT,(unsigned long long)c_pairs0,(unsigned long long)c_sol0,(unsigned long long)c_triples,(unsigned long long)c_fourth,(unsigned long long)c_pairs,(unsigned long long)c_cand,(unsigned long long)c_tests,(unsigned long long)c_flag,(unsigned long long)c_zero,(unsigned long long)c_vsum,(unsigned long long)c_pure);
  return 0;
}
