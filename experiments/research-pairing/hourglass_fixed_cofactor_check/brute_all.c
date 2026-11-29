/* Written by an AI model, not read by a person.
   Review of FIXED_COFACTOR.md, direct check of the reductions of section 1 on ALL centre roots e <= N (default 100000),
   with no Gaussian arithmetic: for every e list all u > v > 0 with u^2 + v^2 = e^2 (two-pointer walk), deviations
   x = 2uv, and
   (1) test x1 + x2 = x3 over all pairs of distinct deviations (a seven-square configuration with centre root e);
   (2) for every prime r | e with r = 2 or r = 3 mod 4: the deviations of e must be exactly r^2 times the deviations
       of e/r  (the reduction "if r | e then r | G for every G of norm e^2");
   (3) for every prime q = 1 mod 4 with q | e: the deviations of e divisible by q^2 must be exactly q^2 times the
       deviations of e/q  (Lemma 1: a line with v_q(x) >= 2 is q times a line of e/q; the others have v_q(x) = 0),
       and no deviation of e may be divisible by q exactly once.
   Prints counts and a last line "# matches" or "# DIFFERS".
   Build: gcc -O2 -o brute_all brute_all.c      Run: ./brute_all 100000 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64;
static int cmp(const void*a,const void*b){ u64 x=*(const u64*)a,y=*(const u64*)b; return x<y?-1:x>y; }
int main(int argc,char**argv){
  u64 N=argc>1?strtoull(argv[1],0,10):100000;
  u64 **dev=calloc(N+1,sizeof(u64*)); int *cnt=calloc(N+1,sizeof(int));
  u64 with1=0,with3=0,pairs=0,rel=0,redchk=0,redbad=0,l1chk=0,l1bad=0,total=0;
  for(u64 e=1;e<=N;e++){
    static u64 X[8192]; int n=0; u64 e2=e*e,u=e;
    for(u64 v=1;;v++){ while(u*u+v*v>e2) u--; if(u<=v) break; if(u*u+v*v==e2){ if(n>=8192){ fprintf(stderr,"too many\n"); return 2; } X[n++]=2*u*v; } }
    qsort(X,n,sizeof(u64),cmp); for(int i=1;i<n;i++) if(X[i]==X[i-1]){ printf("EQUAL DEVIATIONS e=%llu\n",(unsigned long long)e); redbad++; }
    dev[e]=malloc(sizeof(u64)*(n?n:1)); for(int i=0;i<n;i++) dev[e][i]=X[i]; cnt[e]=n; total+=n;
    if(n>=1) with1++; if(n>=3) with3++;
    for(int a=0;a<n;a++) for(int b=a+1;b<n;b++){ pairs++; u64 s=X[a]+X[b]; if(bsearch(&s,X,n,sizeof(u64),cmp)){ rel++; printf("RELATION e=%llu %llu + %llu\n",(unsigned long long)e,(unsigned long long)X[a],(unsigned long long)X[b]); } }
    u64 m=e; for(u64 r=2;r*r<=m||m>1;r++){ if(r*r>m) r=m; if(m%r) continue; while(m%r==0) m/=r;
      u64 f=e/r; 
      if(r==2||r%4==3){ redchk++; int good=(cnt[f]==n); for(int i=0;good&&i<n;i++) if(X[i]!=r*r*dev[f][i]) good=0; if(!good){ redbad++; printf("REDUCTION FAILS e=%llu r=%llu\n",(unsigned long long)e,(unsigned long long)r); } }
      else { l1chk++; int j=0,good=1; for(int i=0;i<n;i++){ if(X[i]%r) continue; if(X[i]%(r*r)){ good=0; break; } if(j>=cnt[f]||X[i]!=r*r*dev[f][j]){ good=0; break; } j++; } if(j!=cnt[f]) good=0;
        if(!good){ l1bad++; printf("LEMMA 1 FAILS e=%llu q=%llu\n",(unsigned long long)e,(unsigned long long)r); } }
      if(m==1) break; }
  }
  printf("centre roots e <= %llu: with at least one line %llu, with at least three lines %llu, lines in all %llu\n",(unsigned long long)N,(unsigned long long)with1,(unsigned long long)with3,(unsigned long long)total);
  printf("(1) pairs of distinct deviations %llu, relations x1 + x2 = x3: %llu\n",(unsigned long long)pairs,(unsigned long long)rel);
  printf("(2) pairs (e, r), r = 2 or 3 mod 4, r | e: %llu, reduction fails: %llu\n",(unsigned long long)redchk,(unsigned long long)redbad);
  printf("(3) pairs (e, q), q = 1 mod 4, q | e: %llu, Lemma 1 statement fails: %llu\n",(unsigned long long)l1chk,(unsigned long long)l1bad);
  printf("%s\n",(rel==0&&redbad==0&&l1bad==0)?"# matches":"# DIFFERS");
  return 0;
}
