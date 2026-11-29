#include <stdint.h>
uint8_t nondet_uchar(void);
int main(void) {
  int32_t x = nondet_uchar();              /* any byte */
  __ESBMC_assume(x >= 200);                /* assumption: restrict the domain */
  int32_t y = (77 * x + 128) / 256;        /* the C arithmetic */
  __ESBMC_assert(y <= 76, "y <= 76");      /* property */
  return 0;
}
