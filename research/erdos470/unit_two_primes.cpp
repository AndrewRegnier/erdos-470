// Enumerate the three admissible exponent pairs above either known unit core.
// Compile with c++ -O2 -std=c++17, using a compiler with 128-bit integers.
#include <cstdint>
#include <iostream>

using U = std::uint64_t;
using Wide = unsigned __int128;

int main() {
    for (U u : {11ULL, 7767947ULL}) {
        const U A = 35 * u;
        U hits = 0;
        for (U p = A + 2; p < 2 * A; p += 2) {
            if (p % 3 == 0 || p % 5 == 0 || p % 7 == 0) continue;
            Wide power = 1;
            Wide geometric = 0;
            for (unsigned a = 1; a <= 2; ++a) {
                geometric += power;
                power *= p;
                const Wide D = 1 + (p - A) * geometric;
                const Wide B = A * power;
                const U q = static_cast<U>(B / D);
                if (q <= p || q % 2 == 0 || q % 3 == 0 || q % 5 == 0 || q % 7 == 0) continue;
                const Wide rem = B - D * q;
                for (unsigned b = 1; b <= a; ++b) {
                    if (rem * (b == 1 ? 1 : q + 1) == D - 1) {
                        std::cout << u << " " << p << "^" << a << " " << q << "^" << b << "\n";
                        ++hits;
                    }
                }
            }
        }
        std::cout << "core " << u << " integer hits " << hits << "\n";
    }
}
