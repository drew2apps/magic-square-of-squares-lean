/* Written by an AI model (z23), not read by a person.
   All four-form solutions (F0, F8, L, U non-zero squares) with coprime m > n > 0, m <= M, coprime u >= 0, v >= 1,
   u, v <= B. (u -> -u swaps L and U, so u >= 0 loses nothing up to sign.) Prints m n u v.
   usage: ./brute4 M B */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef long long ll;
static int gcd(int a, int b) { while (b) { int t = a % b; a = b; b = t; } return a; }
static int issq(ll x) {
  if (x <= 0) return 0;
  ll r = (ll)sqrt((double)x);
  while (r * r > x) r--;
  while ((r + 1) * (r + 1) <= x) r++;
  return r * r == x;
}
int main(int argc, char **argv) {
  int M = atoi(argv[1]), B = atoi(argv[2]);
  /* coprime (u, v) list */
  int cap = (B + 1) * (B + 1), k = 0;
  int *U = malloc(sizeof(int) * cap), *V = malloc(sizeof(int) * cap);
  for (int v = 1; v <= B; v++)
    for (int u = 0; u <= B; u++)
      if (gcd(u, v) == 1) { U[k] = u; V[k] = v; k++; }
  long cnt = 0;
  for (int m = 2; m <= M; m++)
    for (int n = 1; n < m; n++) {
      if (gcd(m, n) != 1) continue;
      ll m2 = (ll)m * m, n2 = (ll)n * n, C = m2 + n2, mn = (ll)m * n;
      for (int j = 0; j < k; j++) {
        ll u = U[j], v = V[j];
        ll F0 = m2 * v * v + n2 * u * u;
        if (!issq(F0)) continue;
        ll F8 = n2 * v * v + m2 * u * u;
        if (!issq(F8)) continue;
        ll s = 2 * C * (u * u + v * v), t = 8 * mn * u * v;
        if (!issq(s - t) || !issq(s + t)) continue;
        printf("%d %d %lld %lld\n", m, n, u, v);
        cnt++;
      }
    }
  fprintf(stderr, "solutions: %ld, (u,v) pairs: %d\n", cnt, k);
  return 0;
}
