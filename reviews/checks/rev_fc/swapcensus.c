/* Written with Claude (an AI model)
 * REV_FC second task: census of the SWAP class (core|b|, core|a|, 1, 1) only, for all fibres r <= R.
 * Facts used (proved in rev_fc2.md, section 3): (1) the local test at l depends only on (r : s) in P^1(F_l) when l does not divide a b;
 * (2) no prime l = 5 mod 8 divides a b; (3) at l = 1 mod 8 the swap class passes automatically (sigma = 1 + i).
 * So: for every prime l = 5 mod 8, l < BOUND, a table over P^1(F_l) says whether the swap class passes; a fibre is a CANDIDATE
 * iff it passes at every such l. Candidates are then re-tested with the full program (all classes, all l) in Python.
 * usage: ./swapcensus R [BOUND=1000] [RMIN=2]  -> prints "r s" for every candidate with gcd(r, s) = 1, r - s odd. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXP 400
static int nl, ls[MAXP];
static unsigned char *pass[MAXP];   /* index x = r/s mod l, or l for s = 0 */
static int *inv[MAXP];
static uint16_t TAB[256];
static int isprime(int n){ if(n<2) return 0; for(int d=2; d*d<=n; d++) if(n%d==0) return 0; return 1; }
static long gcdl(long a,long b){ while(b){ long t=a%b; a=b; b=t; } return a; }
/* full 16-bit mask at l for the fibre representative (rr, ss), same definition as mask.c */
static uint16_t mask_at(long l, long io, const signed char *ch, long rr, long ss, int *chia, int *chib){
    long s1=((rr*rr-ss*ss)%l+l)%l, s2=(2*rr*ss)%l;
    long a=(s1+s2)%l, b=(s1-s2+l)%l;
    *chia=ch[a]; *chib=ch[b];
    uint16_t m=0;
    for(long k=0;k<=l;k++){
        long u=(k<l)?1:0, v=(k<l)?k:1;
        long t1=((u*u-v*v)%l+l)%l, t2=(2*u*v)%l, A=(t1+t2)%l, B=(t1-t2+l)%l;
        long re[4]={a*t1, b*t1, A*s1, B*s1};
        long im[4]={b*t2, a*t2, B*s2, A*s2};
        int key=0;
        for(int j=0;j<4;j++){
            long zp=(re[j]+io*(im[j]%l))%l, zm=(re[j]+(l-io)*(im[j]%l))%l;
            int cp=ch[zp], cm=ch[zm];
            int okp=(cp>=0&&cm>=0), okm=(cp<=0&&cm<=0);
            key |= okp<<(2*j); key |= okm<<(2*j+1);
        }
        m |= TAB[key];
    }
    return m;
}
int main(int argc,char**argv){
    long R=atol(argv[1]); int BOUND=(argc>2)?atoi(argv[2]):1000; long RMIN=(argc>3)?atol(argv[3]):2;
    for(int key=0;key<256;key++){ uint16_t m=0; for(int idx=0;idx<16;idx++){ int good=1; for(int j=0;j<4;j++){ int bit=((idx>>j)&1)?(key>>(2*j+1))&1:(key>>(2*j))&1; if(!bit) good=0; } if(good) m|=(uint16_t)(1u<<idx);} TAB[key]=m; }
    nl=0;
    for(int l=5;l<BOUND;l++) if(l%8==5 && isprime(l)){
        signed char *ch=malloc(l); memset(ch,-1,l); ch[0]=0;
        for(long x=1;x<l;x++) ch[(x*x)%l]=1;
        long io=-1; for(long x=2;x<l;x++) if((x*x)%l==l-1){ io=x; break; }
        ls[nl]=l; pass[nl]=malloc(l+1); inv[nl]=malloc(sizeof(int)*l);
        inv[nl][0]=0;
        for(long x=1;x<l;x++){ long y=1,e=l-2,bb=x; while(e){ if(e&1) y=y*bb%l; bb=bb*bb%l; e>>=1; } inv[nl][x]=(int)y; }
        for(long x=0;x<=l;x++){
            long rr=(x<l)?x:1, ss=(x<l)?1:0;
            int ca,cb;
            uint16_t m=mask_at(l,io,ch,rr,ss,&ca,&cb);
            if(ca==0||cb==0){ fprintf(stderr,"l=%d divides a b at x=%ld: contradiction with fact (2)\n",l,x); return 1; }
            int triv=(ca<0)|((cb<0)<<1), swap=(cb<0)|((ca<0)<<1);
            if(!((m>>triv)&1)){ fprintf(stderr,"trivial class fails at l=%d x=%ld\n",l,x); return 1; }
            pass[nl][x]=(unsigned char)((m>>swap)&1);
        }
        free(ch);
        nl++;
    }
    fprintf(stderr,"# %d primes l = 5 mod 8 below %d; pass fractions of the swap class over P^1(F_l):",nl,BOUND);
    for(int n=0;n<nl && n<8;n++){ int c=0; for(int x=0;x<=ls[n];x++) c+=pass[n][x]; fprintf(stderr," %d:%d/%d",ls[n],c,ls[n]+1); }
    fprintf(stderr,"\n");
    long ncand=0; unsigned long long npairs=0;
    int rl[MAXP];
    for(long r=RMIN;r<=R;r++){
        for(int n=0;n<nl;n++) rl[n]=(int)(r%ls[n]);
        for(long s=1+(r&1); s<r; s+=2){      /* r - s odd */
            npairs++;
            int ok=1;
            for(int n=0;n<nl;n++){
                int l=ls[n]; int sm=(int)(s%l);
                int x = sm ? (rl[n]*inv[n][sm])%l : l;
                if(!pass[n][x]){ ok=0; break; }
            }
            if(ok && gcdl(r,s)==1){ printf("%ld %ld\n",r,s); ncand++; }
        }
    }
    fprintf(stderr,"# pairs (r, s) with %ld <= r <= %ld, 0 < s < r, r - s odd examined: %llu; candidates (coprime): %ld\n",RMIN,R,npairs,ncand);
    return 0;
}
