/* Written by an AI model (z52), not read by a person.
   z52: the number of primes p = 1 (mod 4) in (A, B], by a segmented sieve of Eratosthenes over the odd numbers.
   usage: z52_pi41 A B STEP   (prints the count for each (A + i STEP, A + (i+1) STEP] and the total)
   build: gcc -O2 -o z52_pi41 z52_pi41.c -lm */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#define SEG (1u << 22)
int main(int argc, char **argv){
  uint64_t A = strtoull(argv[1], 0, 10), B = strtoull(argv[2], 0, 10), STEP = strtoull(argv[3], 0, 10);
  uint64_t R = (uint64_t)sqrtl((long double)B) + 2;
  char *sm = calloc(R + 1, 1); uint64_t *bp = malloc(sizeof(uint64_t) * (R / 2 + 10)); size_t nb = 0;
  for (uint64_t i = 2; i <= R; i++) if (!sm[i]) { if (i > 2) bp[nb++] = i; for (uint64_t j = i * i; j <= R; j += i) sm[j] = 1; }
  uint8_t *seg = malloc(SEG);
  uint64_t total = 0, part = 0, nextb = A + STEP;
  /* odd numbers x = base + 2k, k in [0, SEG), base odd */
  uint64_t base = (A + 1) | 1;   /* first odd > A */
  while (base <= B) {
    memset(seg, 0, SEG);
    uint64_t top = base + 2 * (uint64_t)(SEG - 1);
    for (size_t i = 0; i < nb; i++) { uint64_t p = bp[i]; if (p * p > top) break;
      uint64_t s = p * p; if (s < base) { s = ((base + p - 1) / p) * p; if (!(s & 1)) s += p; }
      for (uint64_t x = s; x <= top; x += 2 * p) seg[(x - base) >> 1] = 1; }
    for (uint64_t k = 0; k < SEG; k++) { uint64_t x = base + 2 * k; if (x > B) break;
      while (x > nextb) { printf("(%llu, %llu] %llu\n", (unsigned long long)(nextb - STEP), (unsigned long long)nextb, (unsigned long long)part); part = 0; nextb += STEP; }
      if (!seg[k] && (x & 3) == 1 && x > 1) { total++; part++; } }
    base = top + 2;
  }
  while (nextb <= B) { printf("(%llu, %llu] %llu\n", (unsigned long long)(nextb - STEP), (unsigned long long)nextb, (unsigned long long)part); part = 0; nextb += STEP; }
  printf("TOTAL (%llu, %llu] %llu\n", (unsigned long long)A, (unsigned long long)B, (unsigned long long)total);
  return 0;
}
