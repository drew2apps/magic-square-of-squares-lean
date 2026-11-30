/* L8 (round 18), (HC2): hourglass_fixed_prime_power/hgfix.solve_fixed(p, 1) for every prime p = 1 (mod 4),
   LO < p <= HI, in C.  Written by an AI model, not read by a person.  Experiment (tier D), not counted.
   Same steps, same order of the configurations and signs, and the same statistics (cands, fourth, tests, zeroC,
   sols) as hgfix.py; only k = 1 (k >= 2 stays with hgfix.py, see hc2_driver.py).
   Differences in method, not in result:
   * primes p = a^2 + b^2 (a > b > 0, the pair of hgfix.gauss_prime) are enumerated by rows b, with a table of the
     odd primes up to HI (a sieve), not by factoring;
   * the candidate primes q (q = 1 mod 4, q^2 dividing Re or Im of pi^2 or pi^4, H = the largest h with q^(2h)
     dividing one of them) are found without factoring: Re, Im of pi^2, pi^4 are, up to powers of 2 and signs,
     products of a, b, a - b, a + b, A1 = a^2 - 2ab - b^2, A2 = a^2 + 2ab - b^2, which are pairwise coprime away from
     2 (gcd(a, b) = 1); q^2 | a, b, a - b or a + b is read from a table of the integers up to 2 sqrt(HI); q^2 | A1 or
     A2 forces q = 1 (mod 8) and a = b (+-1 +- s) (mod q^2) with s^2 = 2 (mod q^2), which is sieved along each row
     for every prime q = 1 (mod 8) with q^2 <= 2 HI; the exponent is then counted by division;
   * Step A (the q-free fourth-power test of N = g0^2 + g1^2, which can exceed 2^128): r0 = floor of the 4th root in
     long double, and r in {r0 - 1, r0, r0 + 1} compared exactly as r^4 = N modulo 2^128 and modulo the prime
     2^61 - 1 (both sides are below 2^128 (2^61 - 1), so this is equality); a fourth power defers p;
   * Step B: the norm of the primitive part is a power of q iff the part is a unit times a power of sigma or of
     conj(sigma) (it is primitive, so not both); tested by exact Gaussian division;
   * every relation is evaluated exactly in 128-bit integers with overflow checks; an overflow, or any step A
     fourth power, DEFERS the whole prime: its statistics are left out here and hc2_driver.py runs hgfix.solve_fixed
     on it (counted there).
   usage: hgfix_k1 sweep LO HI PART NPARTS    (rows b = PART mod NPARTS; the prime table covers (LO, HI] only)
          hgfix_k1 one P C3N C3D [Q H]          (one prime, third line weighted C3N/C3D, optional fixed qlist {Q: H})
   Output: "SOL p q l sigma0 sigma1 lines eps" for each configuration, "DEFER p reason", and a COUNTS line.
   Build: gcc -O2 -Wall -o hgfix_k1 hgfix_k1.c -lm */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
typedef __int128 i128; typedef unsigned __int128 u128; typedef int64_t i64; typedef uint64_t u64;
typedef struct { i128 r, i; } G;
static int ovf;                                            /* set on any overflow */
static i128 mul(i128 x, i128 y){ i128 z; if(__builtin_mul_overflow(x,y,&z)) ovf=1; return z; }
static i128 add(i128 x, i128 y){ i128 z; if(__builtin_add_overflow(x,y,&z)) ovf=1; return z; }
static i128 sub(i128 x, i128 y){ i128 z; if(__builtin_sub_overflow(x,y,&z)) ovf=1; return z; }
static G gm(G x, G y){ G z={sub(mul(x.r,y.r),mul(x.i,y.i)), add(mul(x.r,y.i),mul(x.i,y.r))}; return z; }
static G ga(G x, G y){ G z={add(x.r,y.r),add(x.i,y.i)}; return z; }
static G gs(i128 c, G x){ G z={mul(c,x.r),mul(c,x.i)}; return z; }
static G gc(G x){ G z={x.r,-x.i}; return z; }
static u128 uabs(i128 x){ return x<0?(u128)(-x):(u128)x; }
static u128 ugcd(u128 a, u128 b){ if(!a) return b; if(!b) return a; int s=__builtin_ctzll((u64)(a|b))<64?0:0; (void)s;
  int sh=0; while(!((a|b)&1)){ a>>=1; b>>=1; sh++; } while(!(a&1)) a>>=1;
  while(b){ while(!(b&1)) b>>=1; if(a>b){ u128 t=a; a=b; b=t; } b-=a; } return a<<sh; }
static G primpart(G x, u128 *cc){ u128 c=ugcd(uabs(x.r),uabs(x.i)); *cc=c; if(!c){ G z={0,0}; return z; } G z={x.r/(i128)c, x.i/(i128)c}; return z; }
static int isunit(G x){ return (uabs(x.r)+uabs(x.i))==1; }
/* exact division by sigma = (s, t) of norm q: x / sigma = x conj(sigma) / q */
static int gdiv(G x, G sg, i128 q, G *out){ G y=gm(x,gc(sg)); if(ovf) return 0; if(y.r%q||y.i%q) return 0; out->r=y.r/q; out->i=y.i/q; return 1; }
static const u64 MP=(1ULL<<61)-1;
static u64 mmod(u128 x){ u64 lo=(u64)(x&MP), hi=(u64)(x>>61); u64 r=lo+(hi&MP)+(u64)(hi>>61); while(r>=MP) r-=MP; return r; }
static u64 mmul(u64 a, u64 b){ return mmod((u128)a*b); }
static u64 smod(i128 x){ u64 m=mmod(uabs(x)); return x<0&&m?MP-m:m; }
/* is g0^2 + g1^2 a fourth power (> 1)? exact, see the header */
static int fourth(G g){
  long double N=(long double)g.r*(long double)g.r+(long double)g.i*(long double)g.i; u64 r0=(u64)floorl(sqrtl(sqrtl(N)));
  u64 a=smod(g.r), b=smod(g.i); u64 Nm=(mmul(a,a)+mmul(b,b))%MP; u128 Nw=(u128)g.r*(u128)g.r+(u128)g.i*(u128)g.i; /* mod 2^128 */
  for(u64 r=r0?r0-1:0; r<=r0+1; r++){ u128 r2=(u128)r*r, r4=r2*r2; u64 rm=mmod(r), rm4=mmul(mmul(rm,rm),mmul(rm,rm));
    if(r4==Nw&&rm4==Nm) return 1; }
  return 0;
}
/* ---- per prime ---- */
static i64 c3n=1, c3d=1;
static const int EPS[4][3]={{1,1,1},{1,1,-1},{1,-1,1},{1,-1,-1}};
typedef struct { u64 cands, fourth, tests, zeroC, sols; } St;
static i64 P; static G P4, cP4; static i128 p2;            /* p, pi^4, conj(pi)^4, p^2 */
static i64 Qc; static G SG; static G SW[2][200]; static int SWn; /* sigma powers sigma^j (0) and conj (1), j <= SWn */
static char outbuf[1<<16]; static int outlen;
static int mkpow(int jmax){ if(jmax>=200){ ovf=1; return 0; } SW[0][0].r=1; SW[0][0].i=0; SW[1][0]=SW[0][0];
  for(int j=1;j<=jmax;j++){ SW[0][j]=gm(SW[0][j-1],SG); SW[1][j]=gc(SW[0][j]); } SWn=jmax; return !ovf; }
static G Pi(int m){ if(m==0){ G o={1,0}; return o; } return m>0?P4:cP4; }
static G Sig(int n){ return n>=0?SW[0][4*n]:SW[1][-4*n]; }
static i128 xdev(int l, int m, int n){
  i128 c=(m==0)?p2:1; for(int j=0;j<2*(l-abs(n));j++) c=mul(c,Qc);
  return mul(c,gm(Pi(m),Sig(n)).i); }
static St *ST; static int deferred;
static void try_l(int l, int L[3][2], const int *e){
  ST->tests++; if(!mkpow(4*l)) return;
  i128 x0=xdev(l,L[0][0],L[0][1]), x1=xdev(l,L[1][0],L[1][1]), x2=xdev(l,L[2][0],L[2][1]);
  i128 rel=add(mul(c3d,add(mul(e[0],x0),mul(e[1],x1))),mul(mul(c3n,e[2]),x2));
  if(ovf) return;
  if(rel==0){ ST->sols++; outlen+=snprintf(outbuf+outlen,sizeof outbuf-outlen,"SOL %lld %lld %d (%lld,%lld) [(%d,%d),(%d,%d),(%d,%d)] (%d,%d,%d)\n",
      (long long)P,(long long)Qc,l,(long long)SG.r,(long long)SG.i,L[0][0],L[0][1],L[1][0],L[1][1],L[2][0],L[2][1],e[0],e[1],e[2]); }
}
static void from_C(G Cp, int h, int kind, int mm, int s, const int *e){
  u128 cc; G g=primpart(Cp,&cc); if(ovf) return;
  if(!cc){ ST->zeroC++; return; }
  int v=0; G w=g, t; while(gdiv(w,SG,Qc,&t)){ w=t; v++; } if(ovf) return;
  if(!isunit(w)){ if(v) return; w=g; while(gdiv(w,gc(SG),Qc,&t)){ w=t; v++; } if(ovf) return; if(!isunit(w)) return; }
  if((v+2*h)%4) return;
  int l=(v+2*h)/4; if(l<=h) return;
  int L[3][2]; if(kind==0){ int t2[3][2]={{1,l},{1,-l},{mm,l-h}}; memcpy(L,t2,sizeof L); }
  else { int t2[3][2]={{1,l},{1,s*(l-h)},{mm,l}}; memcpy(L,t2,sizeof L); }
  try_l(l,L,e);
}
/* candidates: q, H */
static int NC; static i64 CQ[64]; static int CH[64];
static void addc(i64 q, int H){ for(int i=0;i<NC;i++) if(CQ[i]==q){ if(H>CH[i]) CH[i]=H; return; } if(NC<64){ CQ[NC]=q; CH[NC]=H; NC++; } else ovf=1; }
static i64 *GS0,*GS1; static i64 GSmax;                  /* gauss prime table for q <= GSmax */
static void gauss_small(i64 q, i64 *s, i64 *t){ if(q<=GSmax&&GS0[q]){ *s=GS0[q]; *t=GS1[q]; return; }
  for(i64 b=1;2*b*b<q;b++){ i64 r=q-b*b, a=(i64)sqrtl((long double)r); while(a*a>r) a--; while((a+1)*(a+1)<=r) a++; if(a*a==r){ *s=a; *t=b; return; } }
  fprintf(stderr,"no gauss prime for %lld\n",(long long)q); exit(4); }
static void solve(i64 p, i64 a, i64 b, St *st){
  ovf=0; outlen=0; St loc={0,0,0,0,0}; ST=&loc;
  P=p; G pi={a,b}; G pi2=gm(pi,pi); P4=gm(pi2,pi2); cP4=gc(P4); p2=(i128)p*p;
  /* (A) */
  for(int ei=0;ei<4;ei++){ const int *e=EPS[ei];
    G C=ga(ga(gs(c3d*e[0],P4),gs(-c3d*e[1],cP4)),gs(mul(c3n*e[2],p2),Pi(0)));
    u128 cc; G g=primpart(C,&cc); if(!cc){ loc.zeroC++; continue; }
    if(uabs(g.r)+uabs(g.i)<=1) continue;
    if(fourth(g)){ loc.fourth++; deferred=1; printf("DEFER %lld fourth\n",(long long)p); return; } }
  /* (B) */
  for(int ci=0;ci<NC;ci++){ i64 q=CQ[ci]; int H=CH[ci]; i64 s0,t0; gauss_small(q,&s0,&t0); Qc=q;
    for(int sgn=0;sgn<2;sgn++){ SG.r=s0; SG.i=sgn?-t0:t0; if(!mkpow(2*H)) break;
      G spw[64]; for(int j=0;j<=2*H;j++) spw[j]=SW[0][j];
      for(int h=1;h<=H;h++){ G s2h=spw[2*h], c2h=gc(s2h);
        for(int ei=0;ei<4;ei++){ const int *e=EPS[ei];
          G base=gm(s2h,ga(gs(c3d*e[0],P4),gs(-c3d*e[1],cP4)));
          for(int m=-1;m<=1;m++){ G Cp=ga(base,gm(gs(mul(c3n*e[2],m==0?p2:1),Pi(m)),c2h)); from_C(Cp,h,0,m,0,e); mkpow(2*H); }
          { int m3=0; G b2=gm(s2h,ga(gs(c3d*e[0],P4),gs(mul(c3n*e[2],p2),Pi(m3))));
            for(int si=0;si<2;si++){ int s=si?-1:1; G c=si?gs(-1,cP4):P4; G Cp=ga(b2,gm(gs(c3d*e[1],c),c2h)); from_C(Cp,h,1,m3,s,e); mkpow(2*H); } } }
        int l=h;
        for(int ei=0;ei<4;ei++){ const int *e=EPS[ei];
          { int L[3][2]={{1,l},{1,-l},{1,0}}; try_l(l,L,e); }
          { int L[3][2]={{1,l},{1,0},{0,l}}; try_l(l,L,e); }
          mkpow(2*H); } }
      if(ovf) break; } if(ovf) break; }
  loc.cands=NC;
  if(ovf){ deferred=1; printf("DEFER %lld overflow\n",(long long)p); return; }
  fputs(outbuf,stdout);
  st->cands+=loc.cands; st->fourth+=loc.fourth; st->tests+=loc.tests; st->zeroC+=loc.zeroC; st->sols+=loc.sols;
}
/* ---- tables ---- */
static i64 *sqtab_q; static int *sqtab_e; static int *sqtab_n; static i64 SQF;   /* q^2 | f, q = 1 mod 4, f <= SQF */
static void build_sq(i64 F){ SQF=F; int *spf=calloc(F+1,sizeof(int)); for(i64 i=2;i<=F;i++) if(!spf[i]) for(i64 j=i;j<=F;j+=i) if(!spf[j]) spf[j]=(int)i;
  sqtab_n=calloc(F+1,sizeof(int)); sqtab_q=malloc((F+1)*2*sizeof(i64)); sqtab_e=malloc((F+1)*2*sizeof(int));
  for(i64 f=2;f<=F;f++){ i64 x=f; while(x>1){ int q=spf[x], e=0; while(x%q==0){ x/=q; e++; }
      if(q%4==1&&e>=2){ int k=sqtab_n[f]++; if(k>=2){ fprintf(stderr,"table\n"); exit(5);} sqtab_q[2*f+k]=q; sqtab_e[2*f+k]=e; } } }
  free(spf); }
static void addsmall(i64 f){ if(f<0) f=-f; if(f>SQF){ fprintf(stderr,"small factor beyond table\n"); exit(6); }
  for(int k=0;k<sqtab_n[f];k++) addc(sqtab_q[2*f+k],sqtab_e[2*f+k]/2); }
static int vq(i64 x, i64 q){ int e=0; if(x<0) x=-x; while(x&&x%q==0){ x/=q; e++; } return e; }
static u64 powmod(u64 a, u64 e, u64 m){ u128 r=1, x=a%m; while(e){ if(e&1) r=r*x%m; x=x*x%m; e>>=1; } return (u64)r; }
int main(int argc, char **argv){
  if(argc<3){ fprintf(stderr,"usage\n"); return 1; }
  St st={0,0,0,0,0}; u64 npk=0, withc=0, ndef=0;
  if(!strcmp(argv[1],"one")){
    i64 p=atoll(argv[2]); c3n=atoll(argv[3]); c3d=atoll(argv[4]); GSmax=0;
    i64 a=0,b=0; gauss_small(p,&a,&b);
    build_sq(2*(i64)sqrtl((long double)p)+10); NC=0;
    if(argc>=7){ addc(atoll(argv[5]),atoi(argv[6])); }
    else { addsmall(a); addsmall(b); addsmall(a-b); addsmall(a+b);
      i64 A1=a*a-2*a*b-b*b, A2=a*a+2*a*b-b*b; /* small p only: trial division */
      for(i64 q=5;q*q<=llabs(A1)||q*q<=llabs(A2);q+=4){ int pr=1; for(i64 d=2;d*d<=q;d++) if(q%d==0){pr=0;break;} if(!pr) continue;
        int e=vq(A1,q); if(vq(A2,q)>e) e=vq(A2,q); if(e>=2) addc(q,e/2); } }
    printf("CANDS"); for(int i=0;i<NC;i++) printf(" %lld:%d",(long long)CQ[i],CH[i]); printf("\n");
    deferred=0; solve(p,a,b,&st);
    printf("COUNTS one p=%lld cands=%llu fourth=%llu tests=%llu zeroC=%llu sols=%llu deferred=%d\n",(long long)p,
      (unsigned long long)st.cands,(unsigned long long)st.fourth,(unsigned long long)st.tests,(unsigned long long)st.zeroC,(unsigned long long)st.sols,deferred);
    return 0; }
  i64 LO=atoll(argv[2]), HI=atoll(argv[3]); int part=atoi(argv[4]), np=atoi(argv[5]);
  /* small primes up to sqrt(2 HI) (table sm); odd n in (LO, HI]: bit (n - B0)/2 of cmp set when n is composite */
  i64 R2=(i64)sqrtl(2.0L*HI)+3; char *sm=calloc(R2+1,1); sm[0]=sm[1]=1;
  for(i64 i=2;i*i<=R2;i++) if(!sm[i]) for(i64 j=i*i;j<=R2;j+=i) sm[j]=1;
  #define ISSMALLP(n) (!sm[n])
  i64 B0=(LO%2)?LO:LO-1; u64 nb=(u64)((HI-B0)/2+1); u64 *cmp=calloc(nb/64+2,8);
  for(i64 r=3;r*r<=HI;r+=2){ if(sm[r]) continue; i64 j=r*r; if(j<B0){ j=((B0+r-1)/r)*r; if(j%2==0) j+=r; }
    for(;j<=HI;j+=2*r){ u64 k=(u64)(j-B0)/2; cmp[k>>6]|=1ULL<<(k&63); } }
  #define ISP(n) (!((cmp[((u64)((n)-B0)/2)>>6]>>(((u64)((n)-B0)/2)&63))&1))
  GSmax=R2; GS0=calloc(GSmax+1,8); GS1=calloc(GSmax+1,8);
  for(i64 a=2;a*a<=GSmax;a++){ for(i64 b=1;b<a&&a*a+b*b<=GSmax;b++){ i64 q=a*a+b*b; if(q%2&&ISSMALLP(q)&&!GS0[q]){ GS0[q]=a; GS1[q]=b; } } }
  build_sq(2*(i64)sqrtl((long double)HI)+10);
  /* primes q = 1 mod 8 with q^2 <= 2 HI, and s^2 = 2 mod q^2 */
  int nq=0; i64 *Q8=malloc(sizeof(i64)*200000), *S8=malloc(sizeof(i64)*200000);
  for(i64 q=17;q*q<=2*HI;q+=8){ if(!ISSMALLP(q)) continue; u64 s=0;
    for(u64 z=2;;z++){ if(powmod(z,(q-1)/2,q)==(u64)q-1){ u64 e=q-1; int t=0; while(!(e&1)){ e>>=1; t++; }   /* Tonelli-Shanks for sqrt(2) */
        u64 M=t, c=powmod(z,e,q), x=powmod(2,(e+1)/2,q), tt=powmod(2,e,q);
        while(tt!=1){ u64 i=0, y=tt; while(y!=1){ y=(u128)y*y%q; i++; } u64 bb=c; for(u64 j=0;j+1<M-i;j++) bb=(u128)bb*bb%q; M=i; c=(u128)bb*bb%q; tt=(u128)tt*c%q; x=(u128)x*bb%q; }
        s=x; break; } }
    u64 q2=(u64)q*q; i128 f=((i128)s*s-2)%(i128)q2; if(f<0) f+=q2;                 /* Hensel: s - (s^2 - 2)/(2s) */
    u64 inv2s=powmod((2*s)%q,q-2,q); i128 corr=(f/q)*inv2s%q; i128 S=((i128)s-corr*q)%(i128)q2; if(S<0) S+=q2;
    if((S*S-2)%(i128)q2){ fprintf(stderr,"hensel\n"); return 7; }
    Q8[nq]=q; S8[nq]=(i64)S; nq++; }
  i64 rowcap=(i64)sqrtl((long double)HI)+10; int *head=malloc(rowcap*sizeof(int)); for(i64 i=0;i<rowcap;i++) head[i]=-1;
  int hcap=1<<20; int *nxt=malloc(hcap*sizeof(int)); i64 *hq=malloc(hcap*sizeof(i64)); i64 *touched=malloc(rowcap*sizeof(i64));
  for(i64 b=1+part; 2*b*b<HI; b+=np){
    i64 b2=b*b, amin=b+1; if(LO>=b2){ i64 t=(i64)sqrtl((long double)(LO-b2)); while(t*t+b2>LO) t--; while(t*t+b2<=LO) t++; if(t>amin) amin=t; }
    i64 amax=(i64)sqrtl((long double)(HI-b2)); while(amax*amax+b2>HI) amax--; while((amax+1)*(amax+1)+b2<=HI) amax++;
    if(amax<amin) continue;
    int nh=0, nt=0;
    for(int k=0;k<nq;k++){ i64 q=Q8[k]; if(b%q==0) continue; i64 q2=q*q, s=S8[k];
      i64 rho[4]={(1+s)%q2,(1-s+q2)%q2,(q2-1+s)%q2,(2*q2-1-s)%q2};
      for(int r=0;r<4;r++){ i64 root=(i64)((i128)(b%q2)*rho[r]%q2); i64 a0=amin+((root-amin%q2)%q2+q2)%q2;
        for(i64 a=a0;a<=amax;a+=q2){ i64 ix=a-amin; if(head[ix]==-1) touched[nt++]=ix;
          if(nh>=hcap){ hcap*=2; nxt=realloc(nxt,hcap*sizeof(int)); hq=realloc(hq,hcap*sizeof(i64)); }
          hq[nh]=q; nxt[nh]=head[ix]; head[ix]=nh; nh++; } } }
    for(i64 a=amin+((amin+b)%2==0); a<=amax; a+=2){ i64 p=a*a+b2; if(!ISP(p)) continue;
      npk++; NC=0; ovf=0; addsmall(a); addsmall(b); addsmall(a-b); addsmall(a+b);
      i64 A1=a*a-2*a*b-b2, A2=a*a+2*a*b-b2;
      for(int hi=head[a-amin]; hi!=-1; hi=nxt[hi]){ i64 q=hq[hi]; int e=vq(A1,q), e2=vq(A2,q); if(e2>e) e=e2;
        if(e<2){ fprintf(stderr,"sieve hit without q^2: p=%lld q=%lld\n",(long long)p,(long long)q); return 8; } addc(q,e/2); }
      if(ovf){ printf("DEFER %lld candidates\n",(long long)p); ndef++; continue; }
      int had=NC>0; deferred=0; solve(p,a,b,&st);
      if(deferred) ndef++; else withc+=had; }
    for(int i=0;i<nt;i++) head[touched[i]]=-1; }
  printf("COUNTS LO=%lld HI=%lld part=%d/%d pk=%llu with_cand=%llu cands=%llu fourth=%llu tests=%llu zeroC=%llu sols=%llu deferred=%llu\n",
    (long long)LO,(long long)HI,part,np,(unsigned long long)(npk-ndef),(unsigned long long)withc,(unsigned long long)st.cands,
    (unsigned long long)st.fourth,(unsigned long long)st.tests,(unsigned long long)st.zeroC,(unsigned long long)st.sols,(unsigned long long)ndef);
  return 0;
}
