// Written with Claude (an AI model) (a separate AI reviewer's program; this line added by the integrator PACKW, the rest unchanged except machine paths replaced by <workspace>/).
// REV_MIX2 task B/D: plain census of fine classes on W_k fibres T = pi tau0^2 / content.
// usage: rev k pre pim Rlo Rhi L m8 mut conjT print
//  m8=1: d3,d4 primes restricted to +-1 mod 8 (author's candidate set); m8=0: every odd prime of s1 s2 (superset)
//  mut: 0 none, 1 drop digit-0 rule (l | d_j is a wildcard), 2 S above pi only, 3 one-sided zero = wildcard, 4 no skip... 
#include "core.h"
static Sig SG[MAXNL];
static int chk2(unsigned short p,int e1,int e2,int mut1){ int lo1,hi1,lo2,hi2;
  if(e1==0){ lo1=mut1?0:2; hi1=2; } else lo1=hi1=(e1>0?0:1);
  if(e2==0){ lo2=mut1?0:2; hi2=2; } else lo2=hi2=(e2>0?0:1);
  for(int x=lo1;x<=hi1;x++) for(int y=lo2;y<=hi2;y++) if(p>>(x+3*y)&1) return 1; return 0; }
static int chk4(Sig*s,int*e,int mut1){ int lo[4],hi[4]; for(int j=0;j<4;j++){ if(e[j]==0){ lo[j]=mut1?0:2; hi[j]=2; } else lo[j]=hi[j]=(e[j]>0?0:1); }
  for(int x=lo[0];x<=hi[0];x++) for(int y=lo[1];y<=hi[1];y++) for(int z=lo[2];z<=hi[2];z++) for(int w=lo[3];w<=hi[3];w++) if(s->sig[x+3*y+9*z+27*w]) return 1; return 0; }
static signed char SYM[2][40][MAXNL]; static ll PR[2][40]; static int NP[2];
static int *LST[2]; static int NLST[2], CAP[2];
static void enumside(int sd,int mut1){ int n=NP[sd]; ll tot=1; for(int i=0;i<n;i++) tot*=3; NLST[sd]=0; int dg[40];
  for(ll code=0;code<tot;code++){ ll c=code; for(int i=0;i<n;i++){ dg[i]=c%3; c/=3; } int ok=1;
    for(int li=0;li<NL&&ok;li++){ int e1=1,e2=1; for(int i=0;i<n;i++){ if(dg[i]==1) e1*=SYM[sd][i][li]; else if(dg[i]==2) e2*=SYM[sd][i][li]; }
      if(!chk2(sd?SG[li].p34:SG[li].p12,e1,e2,mut1)) ok=0; }
    if(ok){ if(NLST[sd]>=CAP[sd]){ CAP[sd]=CAP[sd]?2*CAP[sd]:1024; LST[sd]=realloc(LST[sd],sizeof(int)*CAP[sd]); } LST[sd][NLST[sd]++]=(int)code; } } }
int main(int argc,char**argv){ if(argc<11){ fprintf(stderr,"args\n"); return 1; }
  int k=atoi(argv[1]); ll pre=atoll(argv[2]), pim=atoll(argv[3]); int Rlo=atoi(argv[4]),Rhi=atoi(argv[5]),L=atoi(argv[6]),m8=atoi(argv[7]),mut=atoi(argv[8]),conjT=atoi(argv[9]),pr=atoi(argv[10]);
  init_tables(L,k); if(conjT) pim=-pim; int mut1=(mut==1);
  ll nf=0,nprefilter=0,n12=0,n1234=0,npairs=0,nsurv=0,nfs=0; ll deadat[MAXNL]; memset(deadat,0,sizeof deadat);
  for(int r=Rlo;r<=Rhi;r++) for(int s=-r+1;s<r;s++){ if(((r-s)&1)==0||gcdll(r,s)!=1) continue; if(r<1) continue;
    ll x=(ll)r*r-(ll)s*s, y=2LL*r*s; ll s1=pre*x-pim*y, s2=pre*y+pim*x; ll g=gcdll(s1,s2); s1/=g; s2/=g; nf++;
    int dead=-1; for(int li=0;li<NL;li++){ sigma(&SG[li],li,s1,s2,0,pre,pim,mut==2); if(!SG[li].nonempty){ dead=li; break; } }
    if(dead>=0){ deadat[dead]++; continue; } nprefilter++;
    ll f[40]; int c; NP[0]=NP[1]=0;
    c=factor(s1+s2,f); for(int i=0;i<c;i++) PR[0][NP[0]++]=f[i]; c=factor(s1-s2,f); for(int i=0;i<c;i++) PR[0][NP[0]++]=f[i];
    c=factor(s1,f); for(int i=0;i<c;i++){ int m=f[i]%8; if(f[i]==2) continue; if(m8&&m!=1&&m!=7) continue; PR[1][NP[1]++]=f[i]; }
    c=factor(s2,f); for(int i=0;i<c;i++){ int m=f[i]%8; if(f[i]==2) continue; if(m8&&m!=1&&m!=7) continue; PR[1][NP[1]++]=f[i]; }
    for(int sd=0;sd<2;sd++) for(int i=0;i<NP[sd];i++) for(int li=0;li<NL;li++){ int l=Ls[li]; SYM[sd][i][li]=(PR[sd][i]%l==0)?0:LEG[li][PR[sd][i]%l]; }
    enumside(0,mut1); if(!NLST[0]) continue; n12++; enumside(1,mut1); if(!NLST[1]) continue; n1234++;
    int fs=0; for(int i=0;i<NLST[0];i++) for(int j=0;j<NLST[1];j++){ npairs++; int ok=1; int dg0[40],dg1[40]; ll c0=LST[0][i],c1=LST[1][j];
        for(int q=0;q<NP[0];q++){ dg0[q]=c0%3; c0/=3; } for(int q=0;q<NP[1];q++){ dg1[q]=c1%3; c1/=3; }
        for(int li=0;li<NL&&ok;li++){ int e[4]={1,1,1,1}; for(int q=0;q<NP[0];q++){ if(dg0[q]==1) e[0]*=SYM[0][q][li]; else if(dg0[q]==2) e[1]*=SYM[0][q][li]; }
          for(int q=0;q<NP[1];q++){ if(dg1[q]==1) e[2]*=SYM[1][q][li]; else if(dg1[q]==2) e[3]*=SYM[1][q][li]; }
          if(!chk4(&SG[li],e,mut1)) ok=0; }
        if(ok){ nsurv++; fs=1; if(pr){ ll d[4]={1,1,1,1}; for(int q=0;q<NP[0];q++){ if(dg0[q]==1) d[0]*=PR[0][q]; else if(dg0[q]==2) d[1]*=PR[0][q]; }
            for(int q=0;q<NP[1];q++){ if(dg1[q]==1) d[2]*=PR[1][q]; else if(dg1[q]==2) d[3]*=PR[1][q]; }
            printf("SURV r=%d s=%d T=%lld%+lldi d=(%lld,%lld,%lld,%lld)\n",r,s,s1,s2,d[0],d[1],d[2],d[3]); } } }
    nfs+=fs; }
  printf("k=%d pi=%lld%+lldi R=[%d,%d] L=%d (NL=%d primes) m8=%d mut=%d : fibres=%lld pass_emptiness=%lld d12_nonempty=%lld d34_also=%lld pairs=%lld surviving_classes=%lld fibres_with_survivor=%lld\n",
    k,pre,pim,Rlo,Rhi,L,NL,m8,mut,nf,nprefilter,n12,n1234,npairs,nsurv,nfs);
  printf("DEADAT"); for(int li=0;li<NL;li++) if(deadat[li]) printf(" %d:%lld",Ls[li],deadat[li]); printf("\n"); return 0; }
