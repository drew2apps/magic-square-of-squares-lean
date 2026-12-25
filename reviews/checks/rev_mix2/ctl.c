// Written with Claude (an AI model) (a separate AI reviewer's program; this line added by the integrator PACKW, the rest unchanged except machine paths replaced by <workspace>/).
// REV_MIX2 task C: positive controls on real pairs. True classes of the Z_j whose norm is a perfect square
// must (a) obey the digit rules at every l and (b) lie in (the projection of) Sigma_l(T) from core.h.
// usage: ctl gen BOUND L minsq   |   ctl wk k pre pim RT RS L
#include "core.h"
static i128 isq(i128 n){ if(n<0) return -1; i128 r=(i128)sqrtl((long double)n); while(r*r>n) r--; while((r+1)*(r+1)<=n) r++; return r*r==n?r:-1; }
static ll core_of(ll g){ ll pr[40]; if(g<0) g=-g; int c=factor(g,pr); ll d=1; for(int i=0;i<c;i++){ int e=0; ll x=g; while(x%pr[i]==0){ x/=pr[i]; e++; } if(e&1) d*=pr[i]; } return d; }
static ll cnt[5], nstruct_fail, ndigit_checks, ndigit_fail, nzero_digits, nsig_checks, nsig_fail, npairs_tested, nonpm8, nprimes_d;
static void test_pair(ll s1,ll s2,ll t1,ll t2,int mode,ll pre,ll pim,int minsq,int verbose){
  ll a=s1+s2,b=s1-s2,A=t1+t2,B=t1-t2; i128 zr[4]={(i128)a*t1,(i128)b*t1,(i128)A*s1,(i128)B*s1}, zi[4]={(i128)b*t2,(i128)a*t2,(i128)B*s2,(i128)A*s2};
  int sq[4],nsq=0; for(int j=0;j<4;j++){ sq[j]=isq(zr[j]*zr[j]+zi[j]*zi[j])>=0; nsq+=sq[j]; } cnt[nsq]++; if(nsq<minsq) return; npairs_tested++;
  ll d[4]={0,0,0,0};
  for(int j=0;j<4;j++) if(sq[j]){ ll X=(ll)zr[j],Y=(ll)zi[j]; ll g=gcdll(X,Y); if(g==0){ d[j]=1; continue; } X/=g; Y/=g; d[j]=core_of(g);
    i128 n=isq((i128)X*X+(i128)Y*Y); int ok=0; for(int sg=-1;sg<=1;sg+=2){ i128 p2=(n+sg*X), q2=(n-sg*X); if((p2&1)||(q2&1)) continue; if(isq(p2/2)>=0&&isq(q2/2)>=0) ok=1; }
    if(!ok){ nstruct_fail++; printf("STRUCTFAIL T=%lld%+lldi S=%lld%+lldi j=%d\n",s1,s2,t1,t2,j+1); }
    ll pr[40]; int c=factor(d[j],pr); for(int i=0;i<c;i++){ nprimes_d++; int m=pr[i]%8; if(m!=1&&m!=7) nonpm8++; } }
  if(verbose) printf("PAIR nsq=%d T=%lld%+lldi S=%lld%+lldi squares=%d%d%d%d d=(%lld,%lld,%lld,%lld)\n",nsq,s1,s2,t1,t2,sq[0],sq[1],sq[2],sq[3],d[0],d[1],d[2],d[3]);
  Sig sg; for(int li=0;li<NL;li++){ int l=Ls[li]; int lo[4],hi[4];
    for(int j=0;j<4;j++){ lo[j]=0; hi[j]=2; if(!sq[j]) continue; int rr=md((ll)(zr[j]%l),l), ri=md((ll)(zi[j]%l),l); int rp=(rr+IO[li]*ri)%l, rm=md(rr-(ll)IO[li]*ri,l);
      int e=(d[j]%l==0)?0:LEG[li][d[j]%l]; ndigit_checks++; int bad=0;
      if(e==0){ nzero_digits++; if(rp||rm) bad=1; } else { if(rp&&LEG[li][rp]!=e) bad=1; if(rm&&LEG[li][rm]!=e) bad=1; }
      if(bad){ ndigit_fail++; printf("DIGITFAIL l=%d T=%lld%+lldi S=%lld%+lldi j=%d d=%lld\n",l,s1,s2,t1,t2,j+1,d[j]); }
      lo[j]=hi[j]=(e==0?2:(e>0?0:1)); }
    for(int j=0;j<4;j++) FREEJ[j]=!sq[j];
    sigma(&sg,li,s1,s2,mode,pre,pim,0); nsig_checks++; int found=0;
    for(int x=lo[0];x<=hi[0]&&!found;x++) for(int y=lo[1];y<=hi[1]&&!found;y++) for(int z=lo[2];z<=hi[2]&&!found;z++) for(int w=lo[3];w<=hi[3]&&!found;w++) if(sg.sig[x+3*y+9*z+27*w]) found=1;
    if(!found){ nsig_fail++; printf("SIGMAFAIL l=%d T=%lld%+lldi S=%lld%+lldi d=(%lld,%lld,%lld,%lld) squares=%d%d%d%d\n",l,s1,s2,t1,t2,d[0],d[1],d[2],d[3],sq[0],sq[1],sq[2],sq[3]); } } }
static void summary(const char*tag){ printf("%s: pairs by number of square norms: 0:%lld 1:%lld 2:%lld 3:%lld 4:%lld | tested=%lld structure_fail=%lld class_primes=%lld not_pm1_mod8=%lld digit_checks=%lld (zero digits %lld) digit_fail=%lld sigma_checks=%lld sigma_fail=%lld\n",
  tag,cnt[0],cnt[1],cnt[2],cnt[3],cnt[4],npairs_tested,nstruct_fail,nprimes_d,nonpm8,ndigit_checks,nzero_digits,ndigit_fail,nsig_checks,nsig_fail); }
int main(int argc,char**argv){
  if(!strcmp(argv[1],"gen")){ int Bd=atoi(argv[2]),L=atoi(argv[3]),minsq=atoi(argv[4]); init_tables(L,0);
    for(ll s1=1;s1<=Bd;s1+=2) for(ll s2=-Bd+(Bd&1);s2<=Bd;s2+=2){ if(gcdll(s1,s2)!=1) continue;
      for(ll t1=1;t1<=Bd;t1+=2) for(ll t2=-Bd+(Bd&1);t2<=Bd;t2+=2){ if(gcdll(t1,t2)!=1) continue; test_pair(s1,s2,t1,t2,1,1,0,minsq,minsq>=3); } }
    char tag[64]; sprintf(tag,"GEN B=%d L=%d minsq=%d",Bd,L,minsq); summary(tag); }
  else { int k=atoi(argv[2]); ll pre=atoll(argv[3]),pim=atoll(argv[4]); int RT=atoi(argv[5]),RS=atoi(argv[6]),L=atoi(argv[7]); init_tables(L,k);
    for(int r=1;r<=RT;r++) for(int s=-r+1;s<r;s++){ if(((r-s)&1)==0||gcdll(r,s)!=1) continue; ll x=(ll)r*r-(ll)s*s,y=2LL*r*s; ll s1=pre*x-pim*y,s2=pre*y+pim*x; ll g=gcdll(s1,s2); s1/=g; s2/=g;
      for(int cj=0;cj<2;cj++){ ll qim=cj?-pim:pim; for(int u=1;u<=RS;u++) for(int v=-u+1;v<u;v++){ if(((u-v)&1)==0||gcdll(u,v)!=1) continue; ll X=(ll)u*u-(ll)v*v,Y=2LL*u*v; ll t1=pre*X-qim*Y,t2=pre*Y+qim*X; ll h=gcdll(t1,t2); t1/=h; t2/=h;
        test_pair(s1,s2,t1,t2,0,pre,pim,1,0); } } }
    char tag[64]; sprintf(tag,"WK k=%d RT=%d RS=%d L=%d",k,RT,RS,L); summary(tag); }
  return 0; }
