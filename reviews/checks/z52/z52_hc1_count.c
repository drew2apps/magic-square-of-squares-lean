/* Written by an AI model (z52), not read by a person.
   z52: an independent recount of the counters of hgm_sweep that depend only on the cofactors M (no Gaussian arithmetic):
   for every block (lo, hi] of 10^6 with hi <= H, the number of M in (lo, hi] whose prime factors are all 1 mod 4 (M >= 5),
   the sum and maximum of T(M) = tau(M^2) = prod (2e + 1), the sum of 4*C(T,3) (step-A triples: 3-subsets times 4 signs),
   and the sum of 2*C(T,2) (step-B pairs: 2-subsets times 2 signs).  Method: a sieve of T, not a factorisation.
   usage: z52_hc1_count H   (prints one line per block)                 build: gcc -O2 -o z52_hc1_count z52_hc1_count.c */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc, char **argv){
  uint64_t H = strtoull(argv[1], 0, 10);
  uint16_t *t = malloc((H + 1) * sizeof(uint16_t));
  uint8_t *comp = calloc(H + 1, 1);
  for (uint64_t i = 0; i <= H; i++) t[i] = 1;
  t[0] = 0; t[1] = 0;                                   /* M = 1 is not counted (the sweep starts at M = 5) */
  for (uint64_t p = 2; p <= H; p++) {
    if (comp[p]) continue;
    for (uint64_t j = p * p; j <= H; j += p) comp[j] = 1;
    if (p % 4 != 1) { for (uint64_t j = p; j <= H; j += p) t[j] = 0; continue; }
    uint64_t pk = p; int k = 1;
    while (1) {
      for (uint64_t j = pk; j <= H; j += pk) if (t[j]) t[j] = (uint16_t)(t[j] / (2 * k - 1) * (2 * k + 1));
      if (pk > H / p) break;
      pk *= p; k++;
    }
  }
  for (uint64_t lo = 0; lo < H; lo += 1000000) {
    uint64_t hi = lo + 1000000, cM = 0, tau = 0, tri = 0, pr = 0; int mx = 0;
    for (uint64_t M = lo + 1; M <= hi; M++) { uint64_t T = t[M]; if (!T) continue;
      cM++; tau += T; if ((int)T > mx) mx = (int)T; tri += 4 * (T * (T - 1) * (T - 2) / 6); pr += 2 * (T * (T - 1) / 2); }
    printf("lo=%llu hi=%llu M=%llu tau=%llu maxtau=%d triples=%llu pairs=%llu\n", (unsigned long long)lo, (unsigned long long)hi,
      (unsigned long long)cM, (unsigned long long)tau, mx, (unsigned long long)tri, (unsigned long long)pr);
  }
  return 0;
}
