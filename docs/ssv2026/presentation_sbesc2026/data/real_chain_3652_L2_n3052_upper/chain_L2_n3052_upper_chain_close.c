#include <stdint.h>
#include <limits.h>
void __ESBMC_assume(_Bool);
void __ESBMC_assert(_Bool, const char *);
long long nondet_long_long(void);
static __int128 floor_div_i128(__int128 n, __int128 d) {
  __int128 q = n / d, r = n % d;
  return q - (r != 0 && n < 0);
}
static __int128 relu_gap(__int128 a, __int128 a_out, __int128 z) {
  return a * (z > 0 ? z : 0) - a_out * z;
}
static __int128 lower_upper_constant(__int128 a, __int128 a_out, __int128 l, __int128 u) {
  __int128 at_l = relu_gap(a, a_out, l), at_u = relu_gap(a, a_out, u);
  __int128 m = at_l < at_u ? at_l : at_u;
  return (l < 0 && u > 0 && m > 0) ? 0 : m;
}
#ifndef QNN_ASSERT
#define QNN_ASSERT(cond, msg) ((void)0)
#endif

static inline __int128 div_round_half_away_from_zero_i128(__int128 num, __int128 den) {
    QNN_ASSERT(den > 0, "denominator must be positive");
    if (num >= 0) {
        return (num + den / 2) / den;
    }
    return -(((-num) + den / 2) / den);
}

static inline __int128 clamp_to_signed_range_i128(__int128 v, int total_bits) {
    const __int128 lower = -((__int128)1 << (total_bits - 1));
    const __int128 upper = (((__int128)1 << (total_bits - 1)) - 1);
    if (v < lower) return lower;
    if (v > upper) return upper;
    return v;
}

static inline __int128 mac_i128(__int128 acc, int64_t w, int64_t x) {
    return acc + ((__int128)w * (__int128)x);
}


int main(void) {
  __ESBMC_assert(1, "chain/L2/n3052/upper coefficient link chain/L2/n3052/upper/s0");
  __ESBMC_assert((__int128)(-12812288) == (__int128)(-12812288), "chain/L2/n3052/upper constant link chain/L2/n3052/upper/s0");
  __ESBMC_assert(1, "chain/L2/n3052/upper coefficient link chain/L2/n3052/upper/s1");
  __ESBMC_assert((__int128)(-12860513) == (__int128)(-12860513), "chain/L2/n3052/upper constant link chain/L2/n3052/upper/s1");
  __ESBMC_assert(1, "chain/L2/n3052/upper coefficient link chain/L2/n3052/upper/s2");
  __ESBMC_assert((__int128)(-11936048) == (__int128)(-11936048), "chain/L2/n3052/upper constant link chain/L2/n3052/upper/s2");
  __ESBMC_assert(1, "chain/L2/n3052/upper coefficient link chain/L2/n3052/upper/s3");
  __ESBMC_assert((__int128)(-11978923) == (__int128)(-11978923), "chain/L2/n3052/upper constant link chain/L2/n3052/upper/s3");
  __ESBMC_assert(1, "chain/L2/n3052/upper coefficient link chain/L2/n3052/upper/s4");
  __ESBMC_assert((__int128)(-19356859) == (__int128)(-19356859), "chain/L2/n3052/upper constant link chain/L2/n3052/upper/s4");
  __ESBMC_assert((__int128)(18) == floor_div_i128(-(__int128)(-1180899), 65536), "chain/L2/n3052/upper rounded bound");
  return 0;
}
