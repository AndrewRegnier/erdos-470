// Verify three cases of the guaranteed excess gap above an anchor's divisor sum.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using Count = std::uint64_t;
using Wide = __uint128_t;

constexpr Count prime_limit = 10'000;

class Search {
public:
    Search(Count anchor, int slots)
        : anchor(anchor), slots(slots), a((2 * anchor - 6) / 6) {
        std::vector<bool> is_prime(prime_limit + 1, true);
        for (Count p = 2; p * p <= prime_limit; ++p) {
            if (is_prime[p]) {
                for (Count multiple = p * p; multiple <= prime_limit; multiple += p) {
                    is_prime[multiple] = false;
                }
            }
        }
        for (Count p = 6 * a + 1; p <= prime_limit; p += 2) {
            if (is_prime[p]) {
                primes.push_back(p);
            }
        }

        // When testing a next prime, the r smallest possible primes give
        // the largest index attainable in the remaining r slots.
        numerator.assign(slots + 1, std::vector<Wide>(primes.size(), 1));
        denominator.assign(slots + 1, std::vector<Wide>(primes.size(), 1));
        for (int r = 1; r <= slots; ++r) {
            for (std::size_t i = 0; i + r <= primes.size(); ++i) {
                Count p = primes[i + r - 1];
                numerator[r][i] = numerator[r - 1][i] * (p + 1);
                denominator[r][i] = denominator[r - 1][i] * p;
            }
        }
    }

    void verify() {
        visit(a, a + 1, 0, slots, 0, 0);
        std::cout << anchor << ", " << slots << " primes, " << nodes
                  << " nodes, largest intermediate cap " << max_cap << '\n';
    }

private:
    Count anchor;
    int slots;
    Count a;
    std::vector<Count> primes;
    std::vector<std::vector<Wide>> numerator;
    std::vector<std::vector<Wide>> denominator;
    Count nodes = 0;
    Count max_cap = 0;

    void visit(Wide f, Wide g, std::size_t begin, int remaining,
               Count previous, Count high_excess) {
        ++nodes;
        if (f >= g) {
            return;
        }
        Wide deficiency = g - f;
        Count low_excess = a + 1;
        if (remaining == 1) {
            Wide q = (f - low_excess) / deficiency;
            Wide excess = f - q * deficiency;
            while (q > previous && excess <= high_excess) {
                if (excess % 2 != 0) {
                    throw std::runtime_error("Integral completion in the excess gap");
                }
                excess += deficiency;
                --q;
            }
            return;
        }

        // All products have at most eight prime or successor factors of
        // at most 10001, plus a coefficient of at most 8 * 385.
        Wide cap = (remaining * g - 1) / deficiency - 1;
        if (cap > primes[primes.size() - remaining]) {
            throw std::runtime_error("Prime table is too short");
        }
        max_cap = std::max(max_cap, static_cast<Count>(cap));
        for (std::size_t i = begin; primes[i] <= cap; ++i) {
            if (f * numerator[remaining][i] <= g * denominator[remaining][i]) {
                break;
            }
            Count p = primes[i];
            visit(f * (p + 1), g * p, i + 1, remaining - 1, p,
                  previous == 0 ? (p - 1) / 6 : high_excess);
        }
    }
};

int main() {
    Search(315, 7).verify();
    Search(315, 8).verify();
    Search(1155, 7).verify();
}
