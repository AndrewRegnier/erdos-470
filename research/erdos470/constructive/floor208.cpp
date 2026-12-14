#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using U = std::uint64_t;
using Wide = __uint128_t;

std::string decimal(Wide n) {
    std::string digits;
    do {
        digits += char('0' + n % 10);
        n /= 10;
    } while (n);
    std::reverse(digits.begin(), digits.end());
    return digits;
}

U mod_power(U base, U exponent, U modulus) {
    U result = 1;
    for (; exponent; exponent /= 2) {
        if (exponent % 2)
            result = Wide(result) * base % modulus;
        base = Wide(base) * base % modulus;
    }
    return result;
}

// These seven Miller–Rabin bases give a deterministic test below 2^64.
bool prime(U n) {
    if (n < 2 || n % 2 == 0)
        return n == 2;
    U odd = n - 1;
    while (odd % 2 == 0)
        odd /= 2;
    for (U base : {2, 325, 9375, 28178, 450775, 9780504, 1795265022}) {
        if (base % n == 0)
            continue;
        U residue = mod_power(base % n, odd, n);
        if (residue == 1 || residue == n - 1)
            continue;
        for (U exponent = odd; residue != n - 1 && exponent < (n - 1) / 2;
             exponent *= 2)
            residue = Wide(residue) * residue % n;
        if (residue != n - 1)
            return false;
    }
    return true;
}

struct Factor {
    U prime;
    U power;
    U sigma;
};

struct Search {
    U cap;
    std::vector<U> primes;
    std::vector<Factor> factors;
    U bases = 0, floor_bases = 0, prime_bases = 0, powers = 0;
    U all_floors = 0, violations = 0;
    Wide best_n = 0, best_gap = 0, best_deficiency = 1, best_digit = 0;

    explicit Search(U bound) : cap(bound) {
        // If two or more primes can follow P, p^2 <= cap. Otherwise
        // the branch bound with m=1 gives p^2 < 4*cap / D(P).
        U limit = 1;
        while ((limit + 1) * (limit + 1) <= 4 * cap)
            ++limit;
        std::vector<bool> composite(limit + 1);
        for (U p = 3; p <= limit; p += 2) {
            if (composite[p])
                continue;
            primes.push_back(p);
            if (p <= limit / p)
                for (U k = p * p; k <= limit; k += 2 * p)
                    composite[k] = true;
        }
    }

    void check_gap(Wide n, Wide deficiency) {
        std::vector<Wide> divisors{1};
        for (const auto& f : factors) {
            std::size_t size = divisors.size();
            for (Wide power = f.prime; power <= f.power; power *= f.prime)
                for (std::size_t i = 0; i < size; ++i)
                    divisors.push_back(divisors[i] * power);
        }
        std::sort(divisors.begin(), divisors.end());
        assert(divisors.back() == n);
        divisors.pop_back();
        Wide gap = 0, digit = 0, subtotal = 0;
        for (Wide divisor : divisors) {
            if (divisor > subtotal + gap) {
                gap = divisor - subtotal;
                digit = divisor;
            }
            subtotal += divisor;
        }
        assert(subtotal + deficiency == n);
        Wide quotient = gap / deficiency;
        Wide best_quotient = best_gap / best_deficiency;
        if (quotient > best_quotient ||
            (quotient == best_quotient && (gap % deficiency) * best_deficiency >
             (best_gap % best_deficiency) * deficiency)) {
            best_n = n;
            best_gap = gap;
            best_deficiency = deficiency;
            best_digit = digit;
        }
        if (2 * gap > deficiency) {
            ++violations;
            std::cout << "violation n=" << decimal(n) << " D=" << decimal(deficiency)
                      << " gap=" << decimal(gap) << " digit=" << decimal(digit) << '\n';
        }
    }

    void check_base(U value, U deficiency, U largest) {
        ++bases;
        U q = 2 * value / deficiency;
        U remainder = 2 * value % deficiency;
        if (q <= largest || remainder == 0 || q % 2 == 0)
            return;
        ++floor_bases;
        if (!prime(q))
            return;
        ++prime_bases;

        U power = 1, sigma_power = 1;
        U remaining = deficiency;
        // D(C q^a) = D(C) - remainder * (1 + q + ... + q^(a-1)).
        // Every accepted q^a is at most 2*C since remainder >= 1 and q*D(C) < 2*C.
        while (power <= (remaining - 1) / remainder) {
            remaining -= remainder * power;
            power *= q;
            sigma_power += power;
            ++powers;
            Wide n = Wide(value) * power;
            Wide sigma = 2 * n - remaining;
            bool passes = true;
            for (const auto& f : factors) {
                Wide twice_core = 2 * (n / f.power);
                Wide core_deficiency = twice_core - sigma / f.sigma;
                assert(core_deficiency > 0);
                if (twice_core / core_deficiency != f.prime || twice_core % core_deficiency == 0) {
                    passes = false;
                    break;
                }
            }
            if (passes) {
                ++all_floors;
                factors.push_back({q, power, sigma_power});
                check_gap(n, remaining);
                factors.pop_back();
            }
        }
    }

    void visit(U value, U sigma, std::size_t start, U largest) {
        U deficiency = 2 * value - sigma;
        check_base(value, deficiency, largest);
        U capacity = cap / value;
        for (std::size_t i = start; i < primes.size(); ++i) {
            U p = primes[i];
            if (p > capacity)
                break;
            U m = 0;
            for (U left = capacity; left >= p; left /= p)
                ++m;
            // A viable completed C has I(C) > 2(1 - 1/t), where t > p
            // is its forced largest prime. Since I(C) <= I(value)(p/(p-1))^m,
            // Bernoulli gives p*D(value) < 2*value*(m+1).
            // The left increases and the right decreases as p increases.
            if (Wide(p) * deficiency >= Wide(2) * value * (m + 1))
                break;
            U power = 1, sigma_power = 1;
            while (power <= capacity / p) {
                power *= p;
                sigma_power += power;
                U child = value * power;
                U child_sigma = sigma * sigma_power;
                if (child_sigma >= 2 * child)
                    break;
                factors.push_back({p, power, sigma_power});
                visit(child, child_sigma, i + 1, p);
                factors.pop_back();
            }
        }
    }

    void run() {
        visit(1, 1, 0, 1);
        std::cout << "core_cap=" << cap << " visited_deficient_prefixes=" << bases
                  << " odd_largest_floors_with_remainder=" << floor_bases
                  << " prime_floors=" << prime_bases << " deficient_powers=" << powers
                  << " all_deletion_floors=" << all_floors
                  << " violations=" << violations << '\n';
        if (best_n)
            std::cout << "largest_ratio_n=" << decimal(best_n) << " D=" << decimal(best_deficiency)
                      << " gap=" << decimal(best_gap) << " digit=" << decimal(best_digit) << '\n';
    }
};

int main(int argc, char** argv) {
    U cap = argc == 2 ? std::stoull(argv[1]) : 1000000000000ULL;
    if (argc > 2 || cap < 1 || cap > 10000000000000ULL)
        throw std::invalid_argument("usage: floor208 [core cap from 1 through 10^13]");
    Search(cap).run();
}
