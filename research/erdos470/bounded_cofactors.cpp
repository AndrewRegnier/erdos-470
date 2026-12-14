// Emit all roots y whose base can still reach abundance after the specified
// larger primes are adjoined. The Python checker consumes these rows.
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

using Wide = __uint128_t;
using Integer = std::uint64_t;

int main(int argc, char **argv) {
    if (argc != 3) return 1;
    const Integer limit = std::stoull(argv[1]);
    const std::string mode = argv[2];
    if (limit > 1000000000 || (mode != "ordinary" && mode != "square" && mode != "powers"))
        return 1;

    // A composite root within the supported range has a least prime below 32768.
    std::vector<std::uint16_t> least(limit / 2 + 1);
    for (Integer p = 3; p * p <= limit; p += 2) {
        if (least[p / 2]) continue;
        for (Integer j = p * p; j <= limit; j += 2 * p)
            if (!least[j / 2]) least[j / 2] = p;
    }
    for (Integer y = 3; y <= limit; y += 2) {
        Integer residual = y, last = 0, numerator = 1, denominator = 1;
        Wide sum = 1, square_sum = 1;
        while (residual > 1) {
            const Integer p = least[residual / 2] ? least[residual / 2] : residual;
            Wide term = 1, square_term = 1;
            do {
                residual /= p;
                term = p * term + 1;
                square_term = p * (p * square_term + 1) + 1;
            } while (residual % p == 0);
            sum *= term;
            square_sum *= square_term;
            numerator *= p;
            denominator *= p - 1;
            last = p;
        }
        if (mode == "powers") {
            if (square_sum < Wide(2) * y * y &&
                Wide(numerator) * (last + 2) > Wide(2) * denominator * (last + 1))
                std::cout << y << ' ' << numerator << ' ' << denominator << ' ' << last << '\n';
        } else {
            const Integer m = mode == "ordinary" ? y : y * y;
            const Wide s = mode == "ordinary" ? sum : square_sum;
            if (s < 2 * m && s * (last + 2) * (last + 2) > Wide(2) * m * (last + 1) * (last + 1))
                std::cout << y << ' ' << Integer(s) << ' ' << last << '\n';
        }
    }
}
