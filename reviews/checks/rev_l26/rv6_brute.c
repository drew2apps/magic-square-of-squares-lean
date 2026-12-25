// Written with Claude (an AI model) for this project: program of the separate AI review REV_L26, copied unedited below this line
// except machine paths (now <workspace>/); it ran in the review's own folder, beside files that are not in the repository.
/* REV_L26 check 6a: all 26 matrices, all ordered triples of distinct primes 1 mod 4 below B, both conjugates of each:
   exact test of E1 = 0 and E2 = 0 with n_a = Im(prod_j b_j(K[j][a])), b(k) = (pi^(1+k) conj(pi)^(1-k))^2. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef __int128 L;
typedef struct { L re, im; } G;
static G mul(G a, G b){ G r = { a.re*b.re - a.im*b.im, a.re*b.im + a.im*b.re }; return r; }
static int K[26][3][4];
int main(int argc, char **argv){
  int B = atoi(argv[1]);
  FILE *f = fopen(argv[2], "r"); /* 26 matrices, 12 ints each */
  for (int o=0;o<26;o++) for(int j=0;j<3;j++) for(int a=0;a<4;a++) if (fscanf(f, "%d", &K[o][j][a])!=1) return 1;
  fclose(f);
  static int pr[2000], xs[2000], ys[2000]; int np=0;
  for (int p=5;p<B;p+=4){ int isp=1; for(int d=2; d*d<=p; d++) if(p%d==0){isp=0;break;}
    if(!isp) continue; for(int x=1;x*x<p;x++){ int y2=p-x*x; int y=0; while((y+1)*(y+1)<=y2) y++; if(y*y==y2){ pr[np]=p; xs[np]=x; ys[np]=y; np++; break; } } }
  /* bvals[q][s][k+1] : b(k) for prime q with conjugate choice s */
  static G bv[2000][2][3];
  for (int q=0;q<np;q++) for (int s=0;s<2;s++){
    G pi = { xs[q], s? -ys[q] : ys[q] }, c = { pi.re, -pi.im };
    G pi2 = mul(pi,pi), c2 = mul(c,c);
    bv[q][s][2] = mul(pi2,pi2); bv[q][s][0] = mul(c2,c2); G p2 = { (L)pr[q]*pr[q], 0 }; bv[q][s][1] = p2;
  }
  long long evals=0, e1=0, e2=0, both=0;
  for (int A=0;A<np;A++) for (int Bq=0;Bq<np;Bq++) if (Bq!=A) for (int C=0;C<np;C++) if (C!=A && C!=Bq)
   for (int s=0;s<8;s++){
    int s0=s&1, s1=(s>>1)&1, s2=(s>>2)&1;
    for (int o=0;o<26;o++){
      L n[4];
      for (int a=0;a<4;a++){ G w = mul(mul(bv[A][s0][K[o][0][a]+1], bv[Bq][s1][K[o][1][a]+1]), bv[C][s2][K[o][2][a]+1]); n[a]=w.im; }
      int z1 = (n[0]+n[1]-n[2]==0), z2 = (n[0]-n[1]-n[3]==0);
      evals++; e1+=z1; e2+=z2;
      if (z1 && z2){ both++; printf("SOLUTION orbit %d primes %d %d %d s=%d\n", o, pr[A], pr[Bq], pr[C], s); }
    }
   }
  printf("B=%d primes=%d evaluations=%lld E1=0: %lld  E2=0: %lld  both: %lld\n", B, np, evals, e1, e2, both);
  return 0;
}
