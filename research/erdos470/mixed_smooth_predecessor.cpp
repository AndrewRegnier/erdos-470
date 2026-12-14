// An exact segmented reciprocal sum for primes splitting at 3*30941.
#include <algorithm>
#include <atomic>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <thread>
#include <vector>

using Word = std::uint64_t;
constexpr Word lower = 1'000'000;
constexpr Word upper = 10'000'000'000;
constexpr Word block = 1 << 20;
constexpr Word scale = Word{1} << 48;
constexpr Word q = 30'941;
constexpr Word period = 12 * q;

struct Totals {
    Word primes = 0;
    Word accepted = 0;
    Word weight = 0;
};

std::vector<Word> sieve_primes() {
    std::vector<bool> composite(100'001);
    std::vector<Word> primes;
    for (Word p = 3; p < composite.size(); p += 2) {
        if (composite[p]) {
            continue;
        }
        primes.push_back(p);
        for (Word j = p * p; j < composite.size(); j += 2 * p) {
            composite[j] = true;
        }
    }
    return primes;
}

std::vector<std::uint8_t> allowed_classes() {
    std::vector<std::uint8_t> quadratic_residue(q);
    for (Word x = 1; x < q; ++x) {
        quadratic_residue[(x * x) % q] = 1;
    }
    std::vector<std::uint8_t> allowed(period);
    for (Word x = 1; x < period; x += 2) {
        if (x % 3 == 0 || x % q == 0) {
            continue;
        }
        bool three_residue = x % 12 == 1 || x % 12 == 11;
        allowed[x] = three_residue == static_cast<bool>(quadratic_residue[x % q]);
    }
    return allowed;
}

Totals sieve_band(unsigned threads) {
    const auto primes = sieve_primes();
    const auto allowed = allowed_classes();
    std::atomic<Word> next{lower + 1};
    std::vector<Totals> totals(threads);
    std::vector<std::thread> workers;
    for (unsigned i = 0; i < threads; ++i) {
        workers.emplace_back([&, i] {
            std::vector<std::uint8_t> composite(block);
            for (;;) {
                Word start = next.fetch_add(2 * block);
                if (start >= upper) {
                    break;
                }
                Word end = std::min(start + 2 * block, upper);
                Word size = (end - start + 1) / 2;
                std::fill_n(composite.begin(), size, 0);
                for (Word p : primes) {
                    Word square = p * p;
                    if (square >= end) {
                        break;
                    }
                    Word first = std::max(square, (start + p - 1) / p * p);
                    if (first % 2 == 0) {
                        first += p;
                    }
                    for (Word j = (first - start) / 2; j < size; j += p) {
                        composite[j] = 1;
                    }
                }
                for (Word j = 0; j < size; ++j) {
                    if (composite[j]) {
                        continue;
                    }
                    ++totals[i].primes;
                    Word p = start + 2 * j;
                    if (allowed[p % period]) {
                        ++totals[i].accepted;
                        totals[i].weight += (scale + p - 1) / p;
                    }
                }
            }
        });
    }
    for (auto& worker : workers) {
        worker.join();
    }
    Totals result;
    for (const auto& item : totals) {
        result.primes += item.primes;
        result.accepted += item.accepted;
        result.weight += item.weight;
    }
    return result;
}

int main(int argc, char** argv) {
    unsigned threads = argc == 2 ? std::stoul(argv[1]) : 4;
    if (threads == 0) {
        throw std::invalid_argument("worker count must be positive");
    }
    auto result = sieve_band(threads);
    std::cout << "All primes: " << result.primes
              << "\nAccepted primes: " << result.accepted
              << "\nReciprocal upper bound: " << result.weight << '/' << scale
              << '\n';
    if (result.weight * 1000 >= 256 * scale) {
        return 1;
    }
}
