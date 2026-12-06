/* Written by an AI model (z37), not read by a person.
   Brute force, no Gaussian integers: for every centre root e in [1, E], every u > v > 0 with u^2 + v^2 = e^2
   (two-pointer walk), print "e u v".  Build: gcc -O2 -o lines lines.c ; run: ./lines E > lines_E.txt */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc, char **argv){
  long long E = atoll(argv[1]);
  for (long long e = 1; e <= E; e++){
    long long t = e*e, u = e - 1, v = 1;
    while (v < u){
      long long s = u*u + v*v;
      if (s == t){ printf("%lld %lld %lld\n", e, u, v); u--; v++; }
      else if (s > t) u--; else v++;
    }
  }
  return 0;
}
