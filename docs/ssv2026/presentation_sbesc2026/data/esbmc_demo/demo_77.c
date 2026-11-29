#include <stdint.h>
uint8_t nondet_uchar(void);
int main(void) {
  int32_t x = nondet_uchar();            /* any byte 0..255 */
  int32_t y = (77 * x + 128) / 256;      /* Q7.8 product, rounded */
  __ESBMC_assert(y <= 77, "y stays within the bound");
  return 0;
}
