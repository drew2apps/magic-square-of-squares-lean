// Written with Claude (an AI model) (a separate AI reviewer's program; this line added by the integrator PACKW, the rest unchanged except machine paths replaced by <workspace>/).
// REV_B9 brute force, written separately (no shared code with rev_b9.c/core9.h or fc3):
// for each W fibre T = tau^2 (tau = r + s i, 0<s<r, coprime, r-s odd) and each candidate class d = (d1,d2,d3,d4),
// the class survives l if SOME sigma = x + y i (mod l), sigma != 0, with S = sigma^2 = t1 + t2 i satisfies, for j = 1..4,
// with Z1 = a t1 + i b t2, Z2 = b t1 + i a t2, Z3 = A s1 + i B s2, Z4 = B s1 + i A s2 (a = s1+s2, b = s1-s2, A = t1+t2, B = t1-t2):
//   l | d_j  => Z_j = 0 (mod l);  else each residue of Z_j at the two primes above l (i -> +-j0, j0^2 = -1) is 0 or has
//   Legendre symbol (d_j / l). Survives if it survives every prime l = 1 mod 4, 5 <= l < L.
// usage: brute R L m8
#include <stdio.h>
#include <stdlib.h>
typedef long long ll;
static ll gcd_(ll a,ll b){ if(a<0)a=-a; if(b<0)b=-b; while(b){ ll t=a%b;a=b;b=t;} return a; }
static ll powm(ll b,ll e,ll m){ ll r=1; b%=m; if(b<0)b+=m; while(e){ if(e&1)r=r*b%m; b=b*b%m; e>>=1;} return r; }
static int leg(ll x,ll l){ x%=l; if(x<0)x+=l; if(!x) return 0; return powm(x,(l-1)/2,l)==1?1:-1; }
static int okres(ll re,ll im,ll j0,ll l,ll d){ // residue test of Z = re + i im for class value d
  ll zp=((re+j0*im)%l+l)%l, zm=((re-j0*im)%l+l)%l;
  if(d%l==0) return zp==0&&zm==0;
  int e=leg(d,l); if(zp&&leg(zp,l)!=e) return 0; if(zm&&leg(zm,l)!=e) return 0; return 1; }
static int survives_l(ll s1,ll s2,ll*d,ll l){ ll j0=0; for(ll x=2;x<l;x++) if((x*x+1)%l==0){ j0=x; break; }
  ll a=s1+s2,b=s1-s2;
  for(ll x=0;x<l;x++) for(ll y=0;y<l;y++){ if(!x&&!y) continue; ll t1=(x*x-y*y)%l, t2=2*x*y%l; ll A=t1+t2, B=t1-t2;
    if(okres(a%l*t1,b%l*t2,j0,l,d[0])&&okres(b%l*t1,a%l*t2,j0,l,d[1])&&okres(A*(s1%l),B*(s2%l),j0,l,d[2])&&okres(B*(s1%l),A*(s2%l),j0,l,d[3])) return 1; }
  return 0; }
static int primes_of(ll n,ll*p){ int c=0; if(n<0)n=-n; for(ll q=3;q*q<=n;q+=2) if(n%q==0){ p[c++]=q; while(n%q==0)n/=q; } while(n%2==0) n/=2; if(n>1)p[c++]=n; return c; }
int main(int argc,char**argv){ int R=atoi(argv[1]),L=atoi(argv[2]),m8=atoi(argv[3]); ll ls[200]; int nl=0;
  for(ll l=5;l<L;l+=4){ int pr=1; for(ll q=2;q*q<=l;q++) if(l%q==0) pr=0; if(pr) ls[nl++]=l; }
  ll nf=0,ns=0;
  for(int r=1;r<=R;r++) for(int s=1;s<r;s++){ if(((r-s)&1)==0||gcd_(r,s)!=1) continue; nf++;
    ll s1=(ll)r*r-(ll)s*s, s2=2LL*r*s; ll P0[40],P1[40],tmp[40]; int n0=0,n1=0,c;
    c=primes_of(s1+s2,tmp); for(int i=0;i<c;i++) P0[n0++]=tmp[i]; c=primes_of(s1-s2,tmp); for(int i=0;i<c;i++) P0[n0++]=tmp[i];
    c=primes_of(s1*s2,tmp); for(int i=0;i<c;i++){ int m=tmp[i]%8; if(m8&&m!=1&&m!=7) continue; P1[n1++]=tmp[i]; }
    ll t0=1,t1=1; for(int i=0;i<n0;i++) t0*=3; for(int i=0;i<n1;i++) t1*=3;
    for(ll c0=0;c0<t0;c0++) for(ll c1=0;c1<t1;c1++){ ll d[4]={1,1,1,1}; ll x=c0; for(int i=0;i<n0;i++){ int g=x%3; x/=3; if(g==1) d[0]*=P0[i]; else if(g==2) d[1]*=P0[i]; }
      x=c1; for(int i=0;i<n1;i++){ int g=x%3; x/=3; if(g==1) d[2]*=P1[i]; else if(g==2) d[3]*=P1[i]; }
      int ok=1; for(int li=0;li<nl&&ok;li++) ok=survives_l(s1,s2,d,ls[li]);
      if(ok){ ns++; printf("BRUTE r=%d s=%d d=(%lld,%lld,%lld,%lld)\n",r,s,d[0],d[1],d[2],d[3]); } } }
  printf("BRUTESUM R=%d L=%d m8=%d fibres=%lld surviving=%lld\n",R,L,m8,nf,ns); return 0; }
