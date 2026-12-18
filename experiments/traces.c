/* Optional accelerator for Stein (1.4.1). Print the traces at odd primes.
 * Count the cubic v² = u³ − 3u² − 1264u + 18496 by finite differences.
 * Compare with companions.count, which evaluates the polynomial directly. */
#include <stdint.h>
#include <stdio.h>

enum { LIMIT = 380000 };
static int8_t symbol[LIMIT + 1];
static unsigned char composite[LIMIT + 1];

static int reduce(int x, int p) {
    x %= p;
    return x < 0 ? x + p : x;
}

static int add(int a, int b, int p) {
    int sum = a + b;
    return sum >= p ? sum - p : sum;
}

int main(void) {
    for (int p = 3; p <= LIMIT; p += 2) {
        if (composite[p]) continue;
        for (int j = 3*p; j <= LIMIT; j += 2*p) composite[j] = 1;
        for (int j = 1; j < p; ++j) symbol[j] = -1;
        int sq = 0, odd = 1;
        for (int j = 1; j <= p/2; ++j) {
            sq = add(sq, odd, p);
            odd += 2;
            symbol[sq] = 1;
        }
        int y = 18496 % p, d = reduce(-1266, p), e = 0, step = 6 % p;
        int trace = 0;
        for (int x = 0; x < p; ++x) {
            trace -= symbol[y];
            y = add(y, d, p);
            d = add(d, e, p);
            e = add(e, step, p);
        }
        printf("%d %d\n", p, trace);
    }
    return ferror(stdout) != 0;
}
