// Written with Claude (an AI model) (a separate AI reviewer's program; this line added by the integrator PACKW, the rest unchanged except machine paths replaced by <workspace>/).
// REV_B9: independent census of fine classes on W (k = 1) fibres T = tau^2, tau = r + s i, 0 < s < r,
// gcd(r, s) = 1, r - s odd. Built on REV_MIX2's core (core9.h = core.h with larger tables + one mutation switch).
// fc3.c was not read. Rules: rev_mix2.md section A, mix2.md section 1.
// usage:
//   rev_b9 win Rlo Rhi L m8 cache mut print     window census, primes l = 1 mod 4, 5 <= l < L
//   rev_b9 fib r s Lcut Lfull m8                single fibre: survivors at l < Lcut, death prime of each up to Lfull
//   rev_b9 cachetest Rlo Rhi L                  cached tables against direct Sigma_l(T) on every fibre
//   m8=1: d3,d4 primes restricted to +-1 mod 8 (MIX2's candidate set); m8=0: every odd prime of s1 s2 (superset)
//   mut: 0 none, 1 digit-0 rule dropped, 3 one-sided zero residue made a wildcard
#include "core9.h"
#include <time.h>
static Sig SG[MAXNL];
static int chk2(unsigned short p,int e1,int e2,int mut1){ int lo1,hi1,lo2,hi2;
  if(e1==0){ lo1=mut1?0:2; hi1=2; } else lo1=hi1=(e1>0?0:1);
  if(e2==0){ lo2=mut1?0:2; hi2=2; } else lo2=hi2=(e2>0?0:1);
  for(int x=lo1;x<=hi1;x++) for(int y=lo2;y<=hi2;y++) if(p>>(x+3*y)&1) return 1; return 0; }
static int chk4(Sig*s,int*e,int mut1){ int lo[4],hi[4]; for(int j=0;j<4;j++){ if(e[j]==0){ lo[j]=mut1?0:2; hi[j]=2; } else lo[j]=hi[j]=(e[j]>0?0:1); }
  for(int x=lo[0];x<=hi[0];x++) for(int y=lo[1];y<=hi[1];y++) for(int z=lo[2];z<=hi[2];z++) for(int w=lo[3];w<=hi[3];w++) if(s->sig[x+3*y+9*z+27*w]) return 1; return 0; }
static signed char SYM[2][40][MAXNL]; static ll PR[2][40]; static int NP[2];
static int *LST[2]; static int NLST[2], CAP[2]; static int NLUSE; // primes used for survival: indices < NLUSE
static void enumside(int sd,int mut1){ int n=NP[sd]; ll tot=1; for(int i=0;i<n;i++) tot*=3; NLST[sd]=0; int dg[40];
  for(ll code=0;code<tot;code++){ ll c=code; for(int i=0;i<n;i++){ dg[i]=c%3; c/=3; } int ok=1;
    for(int li=0;li<NLUSE&&ok;li++){ int e1=1,e2=1; for(int i=0;i<n;i++){ if(dg[i]==1) e1*=SYM[sd][i][li]; else if(dg[i]==2) e2*=SYM[sd][i][li]; }
      if(!chk2(sd?SG[li].p34:SG[li].p12,e1,e2,mut1)) ok=0; }
    if(ok){ if(NLST[sd]>=CAP[sd]){ CAP[sd]=CAP[sd]?2*CAP[sd]:1024; LST[sd]=realloc(LST[sd],sizeof(int)*CAP[sd]); } LST[sd][NLST[sd]++]=(int)code; } } }
// ---- cached Sigma_l(T): Sigma depends on T mod l only, and T -> cT multiplies every Z_j by c (all digits flip if (c/l) = -1)
static Sig *CACHE[MAXNL]; static unsigned short *INV[MAXNL]; static unsigned char FL81[81], FL9[9];
static unsigned short flip9(unsigned short p){ unsigned short q=0; for(int i=0;i<9;i++) if(p>>i&1) q|=1<<FL9[i]; return q; }
static void build_cache(void){ for(int i=0;i<81;i++){ int d[4],x=i; for(int j=0;j<4;j++){ d[j]=x%3; x/=3; if(d[j]<2) d[j]^=1; } FL81[i]=d[0]+3*d[1]+9*d[2]+27*d[3]; }
  for(int i=0;i<9;i++){ int d0=i%3,d1=i/3; if(d0<2) d0^=1; if(d1<2) d1^=1; FL9[i]=d0+3*d1; }
  for(int li=0;li<NL;li++){ int l=Ls[li]; CACHE[li]=malloc(sizeof(Sig)*(l+1)); INV[li]=malloc(sizeof(unsigned short)*l); INV[li][0]=0;
    for(int x=1;x<l;x++) for(int y=1;y<l;y++) if((ll)x*y%l==1){ INV[li][x]=y; break; }
    for(int rho=0;rho<l;rho++) sigma(&CACHE[li][rho],li,1,rho,0,1,0,0); sigma(&CACHE[li][l],li,0,1,0,1,0,0); } }
static void sig_cached(Sig*out,int li,ll s1,ll s2){ int l=Ls[li]; int a=md(s1,l), b=md(s2,l); int idx,c;
  if(a){ idx=(int)((ll)b*INV[li][a]%l); c=a; } else { idx=l; c=b; }
  Sig*src=&CACHE[li][idx]; if(LEG[li][c]>0){ *out=*src; return; }
  memset(out,0,sizeof(*out)); for(int i=0;i<81;i++) if(src->sig[i]) out->sig[FL81[i]]=1; out->p12=flip9(src->p12); out->p34=flip9(src->p34); out->nonempty=src->nonempty; }
// ---- per-fibre census
static ll cnt_f,cnt_surv,cnt_deg,cnt_swap,cnt_othernm,cnt_mixed,cnt_degmiss,cnt_pairs; static int PRINT=1, M8=0;
static ll corell(ll n){ if(n<0)n=-n; ll pr[40]; int c=factor(n,pr); ll d=1; for(int i=0;i<c;i++){ int e=0; ll x=n; while(x%pr[i]==0){ x/=pr[i]; e++; } if(e&1) d*=pr[i]; } return d; }
static void addprimes(int sd,ll*f,int c){ for(int i=0;i<c;i++){ if(f[i]==2) continue; if(sd==1&&M8){ int m=f[i]%8; if(m!=1&&m!=7) continue; } PR[sd][NP[sd]++]=f[i]; } }
// primes of a, b (side 0) and of s1 s2 (side 1) must already be in PR/NP; SG filled for li < NLUSE (or more)
static void census_fibre(int r,int s,ll s1,ll s2,int mut1,int nlfull){
  ll a=s1+s2,b=s1-s2; ll ca=corell(a), cb=corell(b);
  for(int sd=0;sd<2;sd++) for(int i=0;i<NP[sd];i++) for(int li=0;li<nlfull;li++){ int l=Ls[li]; SYM[sd][i][li]=(PR[sd][i]%l==0)?0:LEG[li][PR[sd][i]%l]; }
  enumside(0,mut1); int degseen=0; if(!NLST[0]){ cnt_degmiss++; return; } enumside(1,mut1); if(!NLST[1]){ cnt_degmiss++; return; }
  for(int i=0;i<NLST[0];i++) for(int j=0;j<NLST[1];j++){ cnt_pairs++; int ok=1; int dg0[40],dg1[40]; ll c0=LST[0][i],c1=LST[1][j];
    for(int q=0;q<NP[0];q++){ dg0[q]=c0%3; c0/=3; } for(int q=0;q<NP[1];q++){ dg1[q]=c1%3; c1/=3; }
    for(int li=0;li<NLUSE&&ok;li++){ int e[4]={1,1,1,1}; for(int q=0;q<NP[0];q++){ if(dg0[q]==1) e[0]*=SYM[0][q][li]; else if(dg0[q]==2) e[1]*=SYM[0][q][li]; }
      for(int q=0;q<NP[1];q++){ if(dg1[q]==1) e[2]*=SYM[1][q][li]; else if(dg1[q]==2) e[3]*=SYM[1][q][li]; }
      if(!chk4(&SG[li],e,mut1)) ok=0; }
    if(!ok) continue;
    cnt_surv++; ll d[4]={1,1,1,1}; for(int q=0;q<NP[0];q++){ if(dg0[q]==1) d[0]*=PR[0][q]; else if(dg0[q]==2) d[1]*=PR[0][q]; }
    for(int q=0;q<NP[1];q++){ if(dg1[q]==1) d[2]*=PR[1][q]; else if(dg1[q]==2) d[3]*=PR[1][q]; }
    const char*kind; int ne=(d[0]!=1||d[1]!=1), nf=(d[2]!=1||d[3]!=1);
    if(d[0]==ca&&d[1]==cb&&!nf){ kind="DEGENERATE"; cnt_deg++; degseen=1; }
    else if(d[0]==cb&&d[1]==ca&&!nf){ kind="SWAPPED"; cnt_swap++; }
    else if(ne&&nf){ kind="MIXED"; cnt_mixed++; } else { kind="OTHER_NONMIXED"; cnt_othernm++; }
    if(PRINT&&(kind[0]!='D'||PRINT>1)){
      printf("SURV %s r=%d s=%d T=%lld%+lldi d=(%lld,%lld,%lld,%lld) core(a,b)=(%lld,%lld)",kind,r,s,s1,s2,d[0],d[1],d[2],d[3],ca,cb);
      if(nlfull>NLUSE){ int death=0; for(int li=NLUSE;li<nlfull;li++){ int e[4]={1,1,1,1}; for(int q=0;q<NP[0];q++){ if(dg0[q]==1) e[0]*=SYM[0][q][li]; else if(dg0[q]==2) e[1]*=SYM[0][q][li]; }
          for(int q=0;q<NP[1];q++){ if(dg1[q]==1) e[2]*=SYM[1][q][li]; else if(dg1[q]==2) e[3]*=SYM[1][q][li]; }
          if(!chk4(&SG[li],e,mut1)){ death=Ls[li]; break; } }
        if(death) printf(" dies_at_l=%d",death); else printf(" survives_all_l<%d",Ls[nlfull-1]+1); }
      printf("\n"); } }
  if(!degseen) cnt_degmiss++; }
// ---- sieve factorisation of a(s) = (r+s)^2 - 2 s^2 and b(s) = (r-s)^2 - 2 s^2 for all s of one r
#define PSIEVE 290000
static int SPF[PSIEVE+1]; static int SP[40000], NSP; static ll CA1[40000],CA2[40000],CB1[40000],CB2[40000];
static ll pw(ll b,ll e,ll m){ ll r=1; b%=m; while(e){ if(e&1) r=r*b%m; b=b*b%m; e>>=1; } return r; }
static ll sqrt2(ll p){ for(ll w=1;w<p;w++) if(w*w%p==2) return w; return -1; } // only for checking small p
static ll tonelli(ll n,ll p){ ll q=p-1,S=0; while(!(q&1)){ q>>=1; S++; } ll z=2; while(pw(z,(p-1)/2,p)!=p-1) z++;
  ll M=S,c=pw(z,q,p),t=pw(n,q,p),R=pw(n,(q+1)/2,p); while(t!=1){ ll i=0,tt=t; while(tt!=1){ tt=tt*tt%p; i++; } ll b=c; for(ll j=0;j<M-i-1;j++) b=b*b%p; M=i; c=b*b%p; t=t*c%p; R=R*b%p; } return R; }
static void init_sieve(void){ for(int i=2;i<=PSIEVE;i++) if(!SPF[i]) for(int j=i;j<=PSIEVE;j+=i) if(!SPF[j]) SPF[j]=i;
  NSP=0; for(int p=7;p<=PSIEVE;p++) if(SPF[p]==p&&(p%8==1||p%8==7)){ ll w=tonelli(2,p); if(w*w%p!=2){ fprintf(stderr,"sqrt2 fail %d\n",p); exit(1); }
      SP[NSP]=p; CA1[NSP]=pw((w-1+p)%p,p-2,p); CA2[NSP]=pw((p-w-1+p)%p,p-2,p); CB1[NSP]=pw((1+w)%p,p-2,p); CB2[NSP]=pw((1-w+p)%p,p-2,p); NSP++; } }
static int smallfac(ll n,ll*f){ int c=0; if(n<0)n=-n; while(n>1){ int p=SPF[n]; f[c++]=p; while(n%p==0) n/=p; } return c; }
static int *LA,*LB; static unsigned char *NA,*NB; static int LCAP=0;
static void sieve_row(int r){ if(r>LCAP){ LCAP=r; LA=realloc(LA,sizeof(int)*16*r); LB=realloc(LB,sizeof(int)*16*r); NA=realloc(NA,r); NB=realloc(NB,r); }
  memset(NA,0,r); memset(NB,0,r);
  for(int i=0;i<NSP;i++){ ll p=SP[i]; if((ll)p*p>(ll)4*r*r) break; ll rr=r%p; ll roots[4]={rr*CA1[i]%p,rr*CA2[i]%p,rr*CB1[i]%p,rr*CB2[i]%p};
    for(int k=0;k<4;k++){ ll s0=roots[k]; if(s0==0) s0=p; for(ll s=s0;s<r;s+=p){ if(k<2){ if(NA[s]<16) LA[16*s+NA[s]++]=(int)p; } else { if(NB[s]<16) LB[16*s+NB[s]++]=(int)p; } } } } }
static int fullfac(ll n,int*list,int nl,ll*f){ if(n<0)n=-n; int c=0; for(int i=0;i<nl;i++){ int p=list[i]; if(n%p) { fprintf(stderr,"sieve error\n"); exit(2);} f[c++]=p; while(n%p==0) n/=p; } if(n>1) f[c++]=n; return c; }
int main(int argc,char**argv){
  if(argc<2) return 1; init_sieve();
  if(!strcmp(argv[1],"win")){ int Rlo=atoi(argv[2]),Rhi=atoi(argv[3]),L=atoi(argv[4]); M8=atoi(argv[5]); int cache=atoi(argv[6]),mut=atoi(argv[7]); PRINT=atoi(argv[8]);
    if(mut==3) MUT_ONEZERO=1; int mut1=(mut==1); init_tables(L-1,0); NLUSE=NL; if(cache) build_cache(); clock_t t0=clock();
    for(int r=Rlo;r<=Rhi;r++){ sieve_row(r); ll fr[40]; int cr=smallfac(r,fr);
      for(int s=1;s<r;s++){ if(((r-s)&1)==0||gcdll(r,s)!=1) continue; cnt_f++;
        ll s1=(ll)r*r-(ll)s*s, s2=2LL*r*s;
        for(int li=0;li<NL;li++){ if(cache) sig_cached(&SG[li],li,s1,s2); else sigma(&SG[li],li,s1,s2,0,1,0,0); }
        NP[0]=NP[1]=0; ll f[40]; int c;
        c=fullfac(s1+s2,&LA[16*s],NA[s],f); addprimes(0,f,c); c=fullfac(s1-s2,&LB[16*s],NB[s],f); addprimes(0,f,c);
        addprimes(1,fr,cr); c=smallfac(s,f); addprimes(1,f,c); c=smallfac(r-s,f); addprimes(1,f,c); c=smallfac(r+s,f); addprimes(1,f,c);
        census_fibre(r,s,s1,s2,mut1,NL); } }
    printf("SUMMARY_B9 W r in [%d,%d] l<%d (NL=%d) m8=%d cache=%d mut=%d: fibres=%lld surviving_classes=%lld degenerate=%lld swapped=%lld other_nonmixed=%lld MIXED=%lld fibres_without_degenerate=%lld pairs=%lld cpu=%.1fs\n",
      Rlo,Rhi,L,NL,M8,cache,mut,cnt_f,cnt_surv,cnt_deg,cnt_swap,cnt_othernm,cnt_mixed,cnt_degmiss,cnt_pairs,(double)(clock()-t0)/CLOCKS_PER_SEC); }
  else if(!strcmp(argv[1],"fib")){ int r=atoi(argv[2]),s=atoi(argv[3]),Lcut=atoi(argv[4]),Lfull=atoi(argv[5]); M8=atoi(argv[6]); PRINT=2;
    init_tables(Lfull-1,0); NLUSE=0; while(NLUSE<NL&&Ls[NLUSE]<Lcut) NLUSE++;
    ll s1=(ll)r*r-(ll)s*s, s2=2LL*r*s; for(int li=0;li<NL;li++) sigma(&SG[li],li,s1,s2,0,1,0,0);
    NP[0]=NP[1]=0; ll f[40]; int c; c=factor(s1+s2,f); addprimes(0,f,c); c=factor(s1-s2,f); addprimes(0,f,c);
    c=factor(s1,f); addprimes(1,f,c); c=factor(s2,f); addprimes(1,f,c);
    printf("FIBRE r=%d s=%d a=%lld b=%lld side0 primes:",r,s,s1+s2,s1-s2); for(int i=0;i<NP[0];i++) printf(" %lld",PR[0][i]); printf(" | side1 primes:"); for(int i=0;i<NP[1];i++) printf(" %lld",PR[1][i]); printf("\n");
    census_fibre(r,s,s1,s2,0,NL);
    printf("FIBSUM r=%d s=%d l<%d (%d primes) then up to l<%d (%d primes): surviving=%lld deg=%lld swapped=%lld other_nonmixed=%lld MIXED=%lld\n",r,s,Lcut,NLUSE,Lfull,NL,cnt_surv,cnt_deg,cnt_swap,cnt_othernm,cnt_mixed); }
  else if(!strcmp(argv[1],"cachetest")){ int Rlo=atoi(argv[2]),Rhi=atoi(argv[3]),L=atoi(argv[4]); init_tables(L-1,0); build_cache(); ll n=0,bad=0; Sig x;
    for(int r=Rlo;r<=Rhi;r++) for(int s=1;s<r;s++){ if(((r-s)&1)==0||gcdll(r,s)!=1) continue; ll s1=(ll)r*r-(ll)s*s, s2=2LL*r*s;
      for(int li=0;li<NL;li++){ sigma(&SG[li],li,s1,s2,0,1,0,0); sig_cached(&x,li,s1,s2); n++; if(memcmp(x.sig,SG[li].sig,81)||x.p12!=SG[li].p12||x.p34!=SG[li].p34||x.nonempty!=SG[li].nonempty) bad++; } }
    printf("CACHETEST r in [%d,%d] l<%d: comparisons=%lld mismatches=%lld\n",Rlo,Rhi,L,n,bad); }
  return 0; }
