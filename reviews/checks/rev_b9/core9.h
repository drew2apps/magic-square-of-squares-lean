// Written with Claude (an AI model) (a separate AI reviewer's program; this line added by the integrator PACKW, the rest unchanged except machine paths replaced by <workspace>/).
// REV_MIX2 independent core: tables and Sigma_l(T). Written from the prose definitions only.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef long long ll; typedef __int128 i128;
#define MAXNL 480
static int NL, Ls[MAXNL], IO[MAXNL], NONRES[MAXNL]; static signed char LEG[MAXNL][4096];
static int isprime(int n){ if(n<2) return 0; for(int d=2;d*d<=n;d++) if(n%d==0) return 0; return 1; }
static void init_tables(int Lmax,int kskip){ NL=0; for(int l=5;l<=Lmax;l+=4){ if(!isprime(l)||l==kskip) continue;
    int li=NL++; Ls[li]=l; for(int x=0;x<l;x++) LEG[li][x]=-1; LEG[li][0]=0; for(int x=1;x<l;x++) LEG[li][(x*x)%l]=1;
    IO[li]=0; for(int x=2;x<l;x++) if((x*x+1)%l==0){ IO[li]=x; break; }
    for(int x=2;x<l;x++) if(LEG[li][x]<0){ NONRES[li]=x; break; } } }
static inline int md(ll x,int l){ int r=(int)(x%l); return r<0?r+l:r; }
typedef struct { unsigned char sig[81]; unsigned short p12,p34; int nonempty; } Sig;
// digits: 0 '+', 1 '-', 2 '0'
static int MUT_ONEZERO=0; // mutation control: a residue zero at one prime above l becomes a wildcard
static inline int allow(int li,int r1,int r2){
  if(MUT_ONEZERO && ((r1==0)!=(r2==0))) return 3;
  if(r1==0&&r2==0) return 7;                       // Z_j = 0 mod l: any digit (l | d_j, or l | m with l not | d_j)
  if(r1==0) return LEG[li][r2]>0?1:2;              // zero at one prime above l: symbol of the other
  if(r2==0) return LEG[li][r1]>0?1:2;
  if(LEG[li][r1]!=LEG[li][r2]) return 0;           // rational d_j has the same symbol at both primes
  return LEG[li][r1]>0?1:2; }
static int FREEJ[4]={0,0,0,0}; // positive control only: coordinates whose norm is not a square are left free
static void addS(Sig*sg,int li,ll a,ll b,ll S1,ll S2,ll u,ll v){
  int l=Ls[li]; ll io=IO[li], inv2=(l+1)/2;
  ll t1=(u+v)%l*inv2%l; ll t2=((u-v)%l+l)%l*inv2%l*(l-io)%l;
  ll A=(t1+t2)%l, B=(t1-t2+l)%l, x,y; int al[4];
  x=a*t1%l; y=io*b%l*t2%l; al[0]=allow(li,(int)((x+y)%l),(int)((x-y+l)%l));
  x=b*t1%l; y=io*a%l*t2%l; al[1]=allow(li,(int)((x+y)%l),(int)((x-y+l)%l));
  x=A*S1%l; y=io*B%l*S2%l; al[2]=allow(li,(int)((x+y)%l),(int)((x-y+l)%l));
  x=B*S1%l; y=io*A%l*S2%l; al[3]=allow(li,(int)((x+y)%l),(int)((x-y+l)%l));
  for(int j=0;j<4;j++) if(FREEJ[j]) al[j]=7;
  if(!(al[0]&&al[1]&&al[2]&&al[3])) return;
  for(int d0=0;d0<3;d0++) if(al[0]>>d0&1) for(int d1=0;d1<3;d1++) if(al[1]>>d1&1){ sg->p12|=1<<(d0+3*d1);
   for(int d2=0;d2<3;d2++) if(al[2]>>d2&1) for(int d3=0;d3<3;d3++) if(al[3]>>d3&1){ sg->p34|=1<<(d2+3*d3); sg->sig[d0+3*d1+9*d2+27*d3]=1; sg->nonempty=1; } } }
// mode 0: S = pi' sigma^2, pi' in {pi, conj pi} (W_k; k=1: pi=1).  mode 1: every S mod l.  onlypi: mutation (S above pi only)
static void sigma(Sig*sg,int li,ll s1,ll s2,int mode,ll pre,ll pim,int onlypi){
  int l=Ls[li]; memset(sg,0,sizeof(*sg)); ll a=md(s1+s2,l), b=md(s1-s2,l), S1=md(s1,l), S2=md(s2,l);
  if(mode==0){ ll p1=md(pre+IO[li]*pim,l), p2=md(pre-IO[li]*pim,l);
    for(int sw=0;sw<(onlypi?1:2);sw++){ ll P1=sw?p2:p1, P2=sw?p1:p2;
      for(ll y=0;y<=(l-1)/2;y++) addS(sg,li,a,b,S1,S2,P1,P2*y%l*y%l);
      addS(sg,li,a,b,S1,S2,0,P2); } }
  else { for(int k=0;k<2;k++){ ll sc=k?NONRES[li]:1; for(ll y=0;y<l;y++) addS(sg,li,a,b,S1,S2,sc,sc*y%l); addS(sg,li,a,b,S1,S2,0,sc); } } }
static ll gcdll(ll a,ll b){ if(a<0)a=-a; if(b<0)b=-b; while(b){ ll t=a%b; a=b; b=t; } return a; }
static int factor(ll n,ll*pr){ int c=0; if(n<0)n=-n; for(ll d=2;d*d<=n;d+=(d==2?1:2)) if(n%d==0){ pr[c++]=d; while(n%d==0) n/=d; } if(n>1) pr[c++]=n; return c; }
