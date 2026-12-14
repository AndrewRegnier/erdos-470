#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>

struct Contribution {
    int prime;
    uint32_t bound;
};

int main() {
    constexpr int limit = 1000000000;
    constexpr int cutoff = 10000000;
    constexpr int width = 20000000;
    constexpr uint64_t scale = 1000000000;
    constexpr uint64_t log_two_lower = 693147180;
    constexpr uint64_t divisor_bound = uint64_t(cutoff) * (cutoff - 1);
    constexpr uint64_t tail = (scale * limit + divisor_bound - 1) / divisor_bound;
    constexpr uint32_t threshold = log_two_lower - tail;

    std::vector<bool> prime(cutoff + 1, true);
    prime[0] = prime[1] = false;
    for (int p = 2; p * p <= cutoff; ++p) {
        if (prime[p]) {
            for (int composite = p * p; composite <= cutoff; composite += p) {
                prime[composite] = false;
            }
        }
    }

    std::vector<Contribution> contributions;
    for (int p = 3; p <= cutoff; p += 2) {
        if (!prime[p]) {
            continue;
        }
        // Upper bound for scale * log(1 + 1/p), rounded up.
        const __int128 denominator = __int128(6) * p * p * p;
        const __int128 numerator = __int128(scale) * (6LL * p * p - 3LL * p + 2);
        const auto bound = uint32_t((numerator + denominator - 1) / denominator);
        contributions.push_back({p, bound});
    }

    for (int low = 2; low <= limit; low += width) {
        const int high = std::min(limit, low + width - 2);
        std::vector<uint32_t> sums((high - low) / 2 + 1);
        for (const auto& contribution : contributions) {
            const int p = contribution.prime;
            const int step = p + 1;
            const int first = ((low + step - 1) / step) * step;
            for (int modulus = first; modulus <= high; modulus += step) {
                if (modulus % p) {
                    auto& sum = sums[(modulus - low) / 2];
                    sum = std::min(sum + contribution.bound, threshold + 1);
                }
            }
        }
        for (int modulus = low; modulus <= high; modulus += 2) {
            if (sums[(modulus - low) / 2] > threshold) {
                std::cout << modulus << '\n';
            }
        }
    }
}
