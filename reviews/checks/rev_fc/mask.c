/* Written with Claude (an AI model)
 * REV_FC second task: 16-bit pattern masks of the local test, written from the prose of the claim.
 * usage: ./mask BOUND < fibres   (lines "r s"); prints "r s" followed by one hex mask per prime l = 1 mod 4, 5 <= l < BOUND.
 * bit idx (idx = sum_j 2^j [eps_j = -1], j = 0..3 for Z1..Z4) is set iff some sigma = (u : v) in P^1(F_l) has, for every j,
 * both components Re +- iota Im of Z_j in {0} u {x : chi_l(x) = eps_j}.
 * Z1 = a t1 + i b t2, Z2 = b t1 + i a t2, Z3 = A s1 + i B s2, Z4 = B s1 + i A s2.
 * option -m K : mutation K (1 = drop Z2, 2 = drop Z3 and Z4, 3 = zero components rejected) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXP 1200
static int nl, ls[MAXP], iot[MAXP];
static signed char *chi[MAXP];
static int *T1[MAXP], *T2[MAXP], *AA[MAXP], *BB[MAXP];
static uint16_t TAB[256];
static int isprime(int n){ if(n<2) return 0; for(int d=2; d*d<=n; d++) if(n%d==0) return 0; return 1; }
int main(int argc, char **argv){
    int mut = 0, L = 1000;
    for(int i=1;i<argc;i++){ if(!strcmp(argv[i],"-m")) mut = atoi(argv[++i]); else L = atoi(argv[i]); }
    for(int key=0;key<256;key++){
        uint16_t m=0;
        for(int idx=0;idx<16;idx++){
            int good=1;
            for(int j=0;j<4;j++){
                int bit = ((idx>>j)&1) ? (key>>(2*j+1))&1 : (key>>(2*j))&1;
                if(!bit) good=0;
            }
            if(good) m |= (uint16_t)(1u<<idx);
        }
        TAB[key]=m;
    }
    nl=0;
    for(int l=5;l<L;l++) if(l%4==1 && isprime(l)){
        ls[nl]=l;
        chi[nl]=malloc(l); memset(chi[nl],-1,l); chi[nl][0]=0;
        for(long x=1;x<l;x++) chi[nl][(x*x)%l]=1;
        int io=-1; for(long x=2;x<l;x++) if((x*x)%l==l-1){ io=(int)x; break; }
        if(io<0){ fprintf(stderr,"no iota\n"); return 1; }
        iot[nl]=io;
        T1[nl]=malloc(sizeof(int)*(l+1)); T2[nl]=malloc(sizeof(int)*(l+1));
        AA[nl]=malloc(sizeof(int)*(l+1)); BB[nl]=malloc(sizeof(int)*(l+1));
        for(int k=0;k<=l;k++){
            long u = (k<l)?1:0, v=(k<l)?k:1;
            long t1=((u*u-v*v)%l+l)%l, t2=(2*u*v)%l;
            T1[nl][k]=(int)t1; T2[nl][k]=(int)t2; AA[nl][k]=(int)((t1+t2)%l); BB[nl][k]=(int)((t1-t2+l)%l);
        }
        nl++;
    }
    long long r,s;
    while(scanf("%lld %lld",&r,&s)==2){
        printf("%lld %lld",r,s);
        for(int n=0;n<nl;n++){
            long l=ls[n], io=iot[n];
            long rr=r%l, ss=s%l;
            long s1=((rr*rr-ss*ss)%l+l)%l, s2=(2*rr*ss)%l;
            long a=(s1+s2)%l, b=(s1-s2+l)%l;
            const signed char *ch=chi[n];
            uint16_t m=0;
            /* Z_j^+ = x_j * p_j + (iota y_j) * q_j, Z_j^- = x_j * p_j - (iota y_j) * q_j with
               (x, y; p, q) = (a, b; t1, t2), (b, a; t1, t2), (s1, s2; A, B), (s1, s2; B, A) */
            uint32_t ul=(uint32_t)l;
            uint32_t x[4]={(uint32_t)a,(uint32_t)b,(uint32_t)s1,(uint32_t)s1};
            uint32_t yp[4]={(uint32_t)((io*b)%l),(uint32_t)((io*a)%l),(uint32_t)((io*s2)%l),(uint32_t)((io*s2)%l)};
            uint32_t ym[4]; for(int j=0;j<4;j++) ym[j]=(ul-yp[j])%ul;
            for(int k=0;k<=l;k++){
                uint32_t t1=(uint32_t)T1[n][k], t2=(uint32_t)T2[n][k], A=(uint32_t)AA[n][k], B=(uint32_t)BB[n][k];
                uint32_t p[4]={t1,t1,A,B}, q[4]={t2,t2,B,A};
                int key=0;
                for(int j=0;j<4;j++){
                    uint32_t zp=(x[j]*p[j]+yp[j]*q[j])%ul, zm=(x[j]*p[j]+ym[j]*q[j])%ul;
                    int cp=ch[zp], cm=ch[zm], okp, okm;
                    if(mut==3){ okp=(cp==1&&cm==1); okm=(cp==-1&&cm==-1); }
                    else { okp=(cp>=0&&cm>=0); okm=(cp<=0&&cm<=0); }
                    if((mut==1 && j==1) || (mut==2 && j>=2)){ okp=1; okm=1; }
                    key |= okp<<(2*j); key |= okm<<(2*j+1);
                }
                m |= TAB[key];
                if(m==0xFFFF) break;
            }
            printf(" %04x",m);
        }
        printf("\n");
    }
    return 0;
}
