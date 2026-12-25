// MIX2 fine-class census on W (k=1) and W_k.  Written with Claude (an AI model). Tier D.
// T = pi*tau^2/content, pi=c+di normalised to odd real part, N(pi)=k.  Tables as in MIX census_k2.c (re-validated
// against plain.c).  Fast path: emptiness prefilter, then 64-bit sign masks over the first <=64 primes l (necessary
// conditions only; primes l dividing a class prime are skipped), then an exact check of every remaining candidate
// pair against all primes l = 1 mod 4, l <= L, l not dividing k.
// usage: fc c d R0 R L [checkdeg]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
typedef long long ll; typedef unsigned long long ull;
#define MAXNL 200
int L, nl, NM, ls[MAXNL], iot[MAXNL], nns[MAXNL];
signed char *leg[MAXNL]; int *inv[MAXNL]; int *plist; int npl; int *plist18; int npl18;
unsigned char *tab[MAXNL], *p12[MAXNL], *p34[MAXNL], *q12[MAXNL], *q34[MAXNL], *nonempty[MAXNL];
static int isprime(int n){ if(n<2) return 0; for(int i=2;(ll)i*i<=n;i++) if(n%i==0) return 0; return 1; }
static ll gcdll(ll a,ll b){ if(a<0)a=-a; if(b<0)b=-b; while(b){ll t=a%b;a=b;b=t;} return a; }
static inline int tclass(int li, ll s1, ll s2){ int l=ls[li]; ll x=s1%l; if(x<0)x+=l; ll y=s2%l; if(y<0)y+=l; ll Tp=(x+iot[li]*y)%l, Tm=((x-iot[li]*y)%l+l)%l;
  if(Tm==0) return 2*l+(leg[li][Tp]==1?0:1);
  if(leg[li][Tm]==1) return (int)(Tp*inv[li][Tm]%l);
  return l+(int)(Tp*inv[li][Tm]%l*nns[li]%l); }
ll PC,PD,KK;
double st_ne[MAXNL], st_q4[MAXNL], st_12[MAXNL], st_34[MAXNL], st_f3[MAXNL], st_f34[MAXNL], st_f1[MAXNL];
void build(void){ nl=0;
  for(int l=5;l<=L;l+=4){ if(!isprime(l)) continue; if(KK%l==0) continue; ls[nl]=l;
    leg[nl]=malloc(l); memset(leg[nl],-1,l); leg[nl][0]=0; for(int x=1;x<l;x++) leg[nl][(int)((ll)x*x%l)]=1;
    inv[nl]=malloc(l*sizeof(int)); inv[nl][0]=0; inv[nl][1]=1; for(int x=2;x<l;x++) inv[nl][x]=(int)((ll)(l-l/x)*inv[nl][l%x]%l);
    int iota=0,nn=0; for(int x=2;x<l;x++) if((ll)x*x%l==l-1){iota=x;break;} for(int x=2;x<l;x++) if(leg[nl][x]==-1){nn=x;break;}
    iot[nl]=iota; nns[nl]=nn; ll inv2=inv[nl][2], inv2i=inv[nl][(2*iota)%l];
    int kl=leg[nl][KK%l]; int pc=leg[nl][(int)(((PC+iota*PD)%l+l)%l)];
    int nc=2*l+2; tab[nl]=calloc(nc*81,1); p12[nl]=calloc(nc*9,1); p34[nl]=calloc(nc*9,1); q12[nl]=calloc(nc,1); q34[nl]=calloc(nc,1); nonempty[nl]=calloc(nc,1);
    for(int ti=0;ti<nc;ti++){ ll Tp,Tm; if(ti<2*l){ Tp=ti%l; Tm= ti<l?1:nn; } else { Tp= ti==2*l?1:nn; Tm=0; }
      /* only the classes T can take on W_k: T = +-pi*tau^2 */
      if(kl==1){ if((Tp!=0&&leg[nl][Tp]!=pc)||(Tm!=0&&leg[nl][Tm]!=pc)) continue; }
      else { if(Tp!=0&&Tm!=0&&leg[nl][Tp*Tm%l]==1) continue; }
      ll NT=Tp*Tm%l; ll s1=(Tp+Tm)%l*inv2%l, s2=((Tp-Tm)%l+l)%l*inv2i%l, a=(s1+s2)%l, b=((s1-s2)%l+l)%l;
      unsigned char *T=tab[nl]+ti*81;
      for(int si=0;si<nc;si++){ ll Sp,Sm; if(si<2*l){ Sp=si%l; Sm= si<l?1:nn; } else { Sp= si==2*l?1:nn; Sm=0; }
        ll NS=Sp*Sm%l; if(leg[nl][NT*NS%l]==-1) continue;
        if(kl==1){ if((Sp!=0&&leg[nl][Sp]!=pc)||(Sm!=0&&leg[nl][Sm]!=pc)) continue; }
        else { if(Sp!=0&&Sm!=0&&leg[nl][Sp*Sm%l]==1) continue; }   /* MIX2 fix: on W_k with (k/l)=-1, N(S) is a non-residue or 0 also when l | N(T) */
        ll t1=(Sp+Sm)%l*inv2%l, t2=((Sp-Sm)%l+l)%l*inv2i%l, A=(t1+t2)%l, B=((t1-t2)%l+l)%l;
        ll X[4]={a*t1%l, b*t1%l, A*s1%l, B*s1%l}, Y[4]={b*t2%l, a*t2%l, B*s2%l, A*s2%l};
        int D[4]; int ok=1, simple=1;
        for(int j=0;j<4&&ok;j++){ int zp=(int)((X[j]+iota*Y[j])%l), zm=(int)(((X[j]-iota*Y[j])%l+l)%l); int ep=leg[nl][zp], em=leg[nl][zm];
          if(ep==0&&em==0){ D[j]=7; simple=0; } else if(ep==0) D[j]= em==1?1:2; else if(em==0) D[j]= ep==1?1:2; else if(ep==em) D[j]= ep==1?1:2; else ok=0; }
        if(!ok) continue;
        if(simple) T[(D[0]-1)*27+(D[1]-1)*9+(D[2]-1)*3+(D[3]-1)]=1;
        else for(int p=0;p<81;p++){ int d0=p/27,d1=(p/9)%3,d2=(p/3)%3,d3=p%3; if((D[0]>>d0&1)&&(D[1]>>d1&1)&&(D[2]>>d2&1)&&(D[3]>>d3&1)) T[p]=1; }
      }
      for(int p=0;p<81;p++) if(T[p]){ p12[nl][ti*9+p/9]=1; p34[nl][ti*9+p%9]=1; nonempty[nl][ti]=1; }
      for(int b1=0;b1<2;b1++) for(int b2=0;b2<2;b2++){ if(p12[nl][ti*9+b1*3+b2]) q12[nl][ti]|=1<<(b1*2+b2); if(p34[nl][ti*9+b1*3+b2]) q34[nl][ti]|=1<<(b1*2+b2); }
    }
    /* statistics over all tau mod l (task 4) */
    { double n=0,sne=0,sq=0,s12=0,s34=0,f3=0,f34=0,f1=0;
      for(int r=0;r<l;r++) for(int s=0;s<l;s++){ if(!r&&!s) continue; ll x=((ll)r*r-(ll)s*s)%l, y=2LL*r*s%l; ll s1=((PC*x-PD*y)%l+l)%l, s2=((PC*y+PD*x)%l+l)%l;
        int cl=tclass(nl,s1,s2); n++; unsigned char *T=tab[nl]+cl*81; if(nonempty[nl][cl]) sne++;
        int c4=0; for(int m=0;m<16;m++) if(T[(m>>3&1)*27+(m>>2&1)*9+(m>>1&1)*3+(m&1)]) c4++; sq+=c4/16.0;
        s12+=__builtin_popcount(q12[nl][cl])/4.0; s34+=__builtin_popcount(q34[nl][cl])/4.0;
        int ea=leg[nl][(s1+s2)%l], eb=leg[nl][((s1-s2)%l+l)%l]; if(ea!=0&&eb!=0){ int b0=ea<0,b1=eb<0;
          f3+=T[b0*27+b1*9+3+0]?1:0; f34+=T[b0*27+b1*9+3+1]?1:0; f1+=T[(1-b0)*27+b1*9]?1:0; } else { f3+=1; f34+=1; f1+=1; } }
      st_ne[nl]=sne/n; st_q4[nl]=sq/n; st_12[nl]=s12/n; st_34[nl]=s34/n; st_f3[nl]=f3/n; st_f34[nl]=f34/n; st_f1[nl]=f1/n; }
    nl++; if(nl>=MAXNL) break; }
}
int tl[MAXNL]; ll pe[40]; int ne; ll pf[40]; int nf; ull sme[40], smf[40]; ull AL12[4], AL34[4], V;
typedef unsigned __int128 u128; typedef struct { u128 d1,d2; } pr;
static char *s128(u128 x){ static char buf[8][48]; static int w=0; char *b=buf[w++&7]; char t[48]; int n=0; if(!x) t[n++]='0'; while(x){ t[n++]='0'+(int)(x%10); x/=10; } for(int i=0;i<n;i++) b[i]=t[n-1-i]; b[n]=0; return b; } pr *E,*F; int nE,nF,capE,capF;
static inline int dig(int li, u128 d){ int l=ls[li]; int x=(int)(d%l); if(x==0) return 2; return leg[li][x]==1?0:1; }
#define CACHE 65536
ull cm[CACHE], cz[CACHE]; unsigned char chave[CACHE];
static inline void smask(ll p, ull *m, ull *z){ if(p<CACHE && chave[p]){ *m=cm[p]; *z=cz[p]; return; }
  ull mm=0, zz=0; for(int li=0;li<NM;li++){ int x=(int)(p%ls[li]); if(x==0) zz|=1ULL<<li; else if(leg[li][x]<0) mm|=1ULL<<li; }
  if(p<CACHE){ cm[p]=mm; cz[p]=zz; chave[p]=1; } *m=mm; *z=zz; }
void dfsE(int i, ull m1, ull m2, u128 d1, u128 d2){ if(i==ne){ ull bad=(~m1&~m2&~AL12[0])|(~m1&m2&~AL12[1])|(m1&~m2&~AL12[2])|(m1&m2&~AL12[3]); if(bad&V) return;
    if(nE==capE){capE*=2;E=realloc(E,capE*sizeof(pr));} E[nE].d1=d1;E[nE].d2=d2;nE++; return; }
  dfsE(i+1,m1,m2,d1,d2); dfsE(i+1,m1^sme[i],m2,d1*pe[i],d2); dfsE(i+1,m1,m2^sme[i],d1,d2*pe[i]); }
void dfsF(int i, ull m1, ull m2, u128 d1, u128 d2){ if(i==nf){ ull bad=(~m1&~m2&~AL34[0])|(~m1&m2&~AL34[1])|(m1&~m2&~AL34[2])|(m1&m2&~AL34[3]); if(bad&V) return;
    if(nF==capF){capF*=2;F=realloc(F,capF*sizeof(pr));} F[nF].d1=d1;F[nF].d2=d2;nF++; return; }
  dfsF(i+1,m1,m2,d1,d2); dfsF(i+1,m1^smf[i],m2,d1*pf[i],d2); dfsF(i+1,m1,m2^smf[i],d1,d2*pf[i]); }
/* distinct odd primes of n appended to out (only those = +-1 mod 8 if only18); *core multiplied by primes of odd exponent.
   divisibility by odd p tested as n*pinv (mod 2^64) <= (2^64-1)/p (exact). */
ull *pinv, *plim, *pinv18, *plim18;
int factor(ull n, ll *out, int k, int only18, int *pl, ull *pi, ull *pm, int np, ll *core){ while(!(n&1)) n>>=1;
  for(int ip=0;ip<np;ip++){ ull p=pl[ip]; if(p*p>n) break; if(n*pi[ip]>pm[ip]) continue; int e=0; do{ n/=p; e++; } while(n*pi[ip]<=pm[ip]); if(core&&(e&1)) *core*=p;
    if(!only18|| p%8==1||p%8==7){ int dup=0; for(int j=0;j<k;j++) if(out[j]==(ll)p) dup=1; if(!dup) out[k++]=p; } }
  if(n>1){ if(core) *core*=n; if(!only18|| n%8==1||n%8==7){ int dup=0; for(int j=0;j<k;j++) if(out[j]==(ll)n) dup=1; if(!dup) out[k++]=n; } }
  return k; }
static ull absll(ll x){ return x<0?-(ull)x:(ull)x; }
static ull inv64(ull p){ ull x=p; for(int i=0;i<6;i++) x*=2-p*x; return x; }
int main(int argc,char**argv){ ll c=atoll(argv[1]), d=atoll(argv[2]); int R0=atoi(argv[3]), R=atoi(argv[4]); L=atoi(argv[5]); int checkdeg= argc>6?atoi(argv[6]):0; ll k=c*c+d*d;
  if((c&1)==0){ ll t=c; c=-d; d=t; }
  if(k>1 && (d%4)!=0){ fprintf(stderr,"pi not normalisable\n"); return 1; }
  { int lim=400000; plist=malloc(lim*sizeof(int)); plist18=malloc(lim*sizeof(int)); npl=npl18=0; unsigned char *sv=calloc(lim+1,1);
    for(int p=2;p<=lim;p++){ if(sv[p]) continue; for(ll q=(ll)p*p;q<=lim;q+=p) sv[q]=1; if(p>2){ plist[npl++]=p; if(p%8==1||p%8==7) plist18[npl18++]=p; } }
    pinv=malloc(npl*8); plim=malloc(npl*8); pinv18=malloc(npl18*8); plim18=malloc(npl18*8);
    for(int i=0;i<npl;i++){ pinv[i]=inv64(plist[i]); plim[i]=~0ULL/plist[i]; } for(int i=0;i<npl18;i++){ pinv18[i]=inv64(plist18[i]); plim18[i]=~0ULL/plist18[i]; } }
  PC=c; PD=d; KK=k; clock_t t0=clock(); build(); NM= nl<64?nl:64; capE=capF=1024; E=malloc(capE*sizeof(pr)); F=malloc(capF*sizeof(pr));
  fprintf(stderr,"k=%lld pi=%lld%+lldi tables: %d primes up to %d, mask primes %d (up to %d), %.1fs\n",k,c,d,nl,ls[nl-1],NM,ls[NM-1],(double)(clock()-t0)/CLOCKS_PER_SEC);
  if(R0<=1){ printf("TABLESTATS k=%lld: l (k/l) nonempty meanSigma/16 mean12/4 mean34/4 flip3 flip34 flip1\n",k);
    double a1=0,a2=0,a3=0,a4=0,a5=0,a6=0,a7=0; for(int li=0;li<nl;li++){ printf("TS %d %d %.4f %.4f %.4f %.4f %.4f %.4f %.4f\n",ls[li],(int)leg[li][KK%ls[li]],st_ne[li],st_q4[li],st_12[li],st_34[li],st_f3[li],st_f34[li],st_f1[li]);
      a1+=__builtin_log10(st_ne[li]); a2+=__builtin_log10(st_q4[li]); a3+=__builtin_log10(st_12[li]); a4+=__builtin_log10(st_34[li]); a5+=__builtin_log10((1+st_f3[li])/2); a6+=__builtin_log10((1+st_f34[li])/2); a7+=__builtin_log10((1+st_f1[li])/2); }
    printf("TSLOG10 k=%lld L=%d: nonempty %.2f Sigma %.2f p12 %.2f p34 %.2f onePrimeD3 %.2f onePrimeD3D4sign %.2f onePrimeD1 %.2f\n",k,L,a1,a2,a3,a4,a5,a6,a7); }
  ll nfib=0, npass=0, nstd=0, ndegonly=0, nsurv=0, fibsurv=0, fibE=0, fibF=0, fibEF=0, ncand=0, nexact=0; ll dead[MAXNL]; memset(dead,0,sizeof dead); double sumcls=0, sumclsF=0; ll nFfib=0, nstdass=0; int maxne=0,maxnf=0;
  for(int r=R0<1?1:R0;r<=R;r++){ for(int s=-(r-1);s<r;s++){ if(k==1 && s<=0) continue; if(((r-s)&1)==0) continue; if(gcdll(r,s)!=1) continue;
    ll x=(ll)r*r-(ll)s*s, y=2LL*r*s; ll s1=c*x-d*y, s2=c*y+d*x; ll g=gcdll(s1,s2); s1/=g; s2/=g;
    if((s1&1)==0){ fprintf(stderr,"unexpected even real part\n"); return 1; } if(s1==0||s2==0) continue;
    nfib++; ll a=s1+s2, b=s1-s2; int alive=1;
    for(int li=0;li<NM;li++){ tl[li]=tclass(li,s1,s2); if(!nonempty[li][tl[li]]){ dead[li]++; alive=0; break; } } int havetl=0;
    if(!alive) continue; npass++;
    ll ca=1, cb=1; ne=0; nf=0; ull z;
    if(k==1){ ne=factor(absll(a),pe,ne,0,plist18,pinv18,plim18,npl18,&ca); ne=factor(absll(b),pe,ne,0,plist18,pinv18,plim18,npl18,&cb); }
    else { ne=factor(absll(a),pe,ne,0,plist,pinv,plim,npl,&ca); ne=factor(absll(b),pe,ne,0,plist,pinv,plim,npl,&cb); }
    if(ne>maxne) maxne=ne; { double q=1; for(int i=0;i<ne;i++) q*=3; sumcls+=q; }
    V= NM==64? ~0ULL : ((1ULL<<NM)-1);
    for(int i=0;i<ne;i++){ smask(pe[i],&sme[i],&z); V&=~z; }
    for(int q=0;q<4;q++) AL12[q]=AL34[q]=0;
    for(int li=0;li<NM;li++){ int m=q12[li][tl[li]], n=q34[li][tl[li]]; ull bit=1ULL<<li;
      if(m&1) AL12[0]|=bit; if(m&2) AL12[1]|=bit; if(m&4) AL12[2]|=bit; if(m&8) AL12[3]|=bit;
      if(n&1) AL34[0]|=bit; if(n&2) AL34[1]|=bit; if(n&4) AL34[2]|=bit; if(n&8) AL34[3]|=bit; }
    nE=nF=0; dfsE(0,0,0,1,1); if(!nE) continue; fibE++;
    if(k==1){ nf=factor(r-s,pf,nf,1,plist,pinv,plim,npl,0); nf=factor(r+s,pf,nf,1,plist,pinv,plim,npl,0); nf=factor(r,pf,nf,1,plist,pinv,plim,npl,0); nf=factor(s,pf,nf,1,plist,pinv,plim,npl,0); }
    else { nf=factor(absll(s1),pf,nf,1,plist,pinv,plim,npl,0); nf=factor(absll(s2),pf,nf,1,plist,pinv,plim,npl,0); }
    if(nf>maxnf) maxnf=nf; { double q=1; for(int i=0;i<nf;i++) q*=3; sumclsF+=q; nFfib++; }
    for(int i=0;i<nf;i++){ smask(pf[i],&smf[i],&z); V&=~z; }
    dfsF(0,0,0,1,1); if(!nF) continue; fibEF++;
    int any=0;
    for(int i=0;i<nE;i++) for(int j=0;j<nF;j++){ ncand++; int ok=1;
      int isstd=(k==1 && E[i].d1==(u128)ca&&E[i].d2==(u128)cb&&F[j].d1==1&&F[j].d2==1);
      if(isstd && !checkdeg){ nstdass++; continue; }
      if(!havetl){ for(int li=NM;li<nl;li++) tl[li]=tclass(li,s1,s2); havetl=1; }
      for(int li=0;li<nl&&ok;li++){ int p=dig(li,E[i].d1)*27+dig(li,E[i].d2)*9+dig(li,F[j].d1)*3+dig(li,F[j].d2); if(!tab[li][tl[li]*81+p]) ok=0; }
      nexact++; if(!ok) continue; nsurv++;
      if(isstd){ nstd++; if(checkdeg>1) printf("STD %d %d %s %s %s %s\n",r,s,s128(E[i].d1),s128(E[i].d2),s128(F[j].d1),s128(F[j].d2)); continue; }
      any=1; int e1=(E[i].d1==1&&E[i].d2==1), f1=(F[j].d1==1&&F[j].d2==1);
      printf("SURVIVOR k=%lld tau=%d%+di T=%lld%+lldi d=(%s,%s,%s,%s) %s deg=(%lld,%lld,1,1)\n",k,r,s,s1,s2,s128(E[i].d1),s128(E[i].d2),s128(F[j].d1),s128(F[j].d2),
        (e1&&f1)?"e=1,f=1":(e1?"e=1":(f1?"f=1":"mixed")),ca,cb);
      if(checkdeg>1) printf("NONSTD %d %d %s %s %s %s\n",r,s,s128(E[i].d1),s128(E[i].d2),s128(F[j].d1),s128(F[j].d2)); }
    fibsurv+=any; }
    if(r%1000==0){ fprintf(stderr,"r=%d fibres=%lld pass=%lld nondeg-survivor fibres=%lld %.0fs\n",r,nfib,npass,fibsurv,(double)(clock()-t0)/CLOCKS_PER_SEC); } }
  printf("SUMMARY k=%lld pi=%lld%+lldi r in [%d,%d] L=%d (nl=%d, mask primes %d up to l=%d): fibres=%lld; pass emptiness prefilter=%lld; fibres with nonempty (d1,d2)-projection=%lld; and nonempty (d3,d4)-projection=%lld; standard degenerate class passed the masks, not exact-checked (k=1)=%lld; candidate pairs exact-checked=%lld; surviving classes=%lld (standard degenerate: %lld); FIBRES WITH A NON-DEGENERATE SURVIVING FINE CLASS=%lld; mean 3^ne on prefilter-pass fibres=%.1f, mean 3^nf where computed=%.1f, max ne=%d max nf=%d; time %.0fs\n",
    k,c,d,R0,R,L,nl,NM,ls[NM-1],nfib,npass,fibE,fibEF,nstdass,nexact,nsurv,nstd,fibsurv,npass?sumcls/npass:0,nFfib?sumclsF/nFfib:0,maxne,maxnf,(double)(clock()-t0)/CLOCKS_PER_SEC);
  printf("DEADAT:"); for(int li=0;li<nl;li++) if(dead[li]) printf(" %d:%lld",ls[li],dead[li]); printf("\n");
  return 0; }
