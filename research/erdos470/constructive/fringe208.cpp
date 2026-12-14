// Exact lower-half subset-sum diagnostic for the short pairs of replay207.cpp.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <iterator>
#include <limits>
#include <numeric>
#include <utility>
#include <vector>

using Integer = long long;
using Interval = std::pair<int, int>;

struct Progression {
    int step;
    int residue;

    int first(int low) const {
        return low + (residue - low % step + step) % step;
    }

    int last(int high) const {
        return high - (high % step - residue + step) % step;
    }
};

struct Holes {
    int count = 0;
    int last = 0;
    std::vector<Interval> intervals;

    void add(int low, int high, Progression progression) {
        const int first = progression.first(low);
        const int end = progression.last(high);
        if (first > end) return;
        count += (end - first) / progression.step + 1;
        last = end;
        intervals.emplace_back(first, end);
    }

    int distance(int target, Progression progression) const {
        int best = std::numeric_limits<int>::max();
        const auto next = std::lower_bound(intervals.begin(), intervals.end(),
                                           Interval{target, 0});
        if (next != intervals.end()) best = next->first - target;
        if (next != intervals.begin()) {
            const auto [low, high] = *std::prev(next);
            if (high < target) best = std::min(best, target - high);
            else {
                assert(target > low && target < high);
                best = std::min({best, target - progression.last(target),
                                 progression.first(target) - target});
            }
        }
        assert(best > 0);
        return best;
    }
};

static void append(std::vector<Interval>& sums, Interval interval) {
    if (sums.empty() || interval.first > sums.back().second + 1)
        sums.push_back(interval);
    else
        sums.back().second = std::max(interval.second, sums.back().second);
}

static std::vector<Interval> proper_sums(const std::vector<int>& divisors, int ceiling) {
    std::vector<Interval> sums{{0, 0}}, merged;
    for (int digit : divisors) {
        if (digit > ceiling) break;
        merged.clear();
        std::size_t plain = 0, shifted = 0;
        while (plain < sums.size() ||
               (shifted < sums.size() && sums[shifted].first + digit <= ceiling)) {
            if (shifted == sums.size() || sums[shifted].first + digit > ceiling ||
                (plain < sums.size() && sums[plain].first <= sums[shifted].first + digit)) {
                append(merged, sums[plain++]);
            } else {
                const auto [low, high] = sums[shifted++];
                append(merged, {low + digit, std::min(high + digit, ceiling)});
            }
        }
        sums.swap(merged);
    }
    return sums;
}

static void print_witness(const std::vector<int>& divisors, int target) {
    std::vector<int> digit_used(target + 1);
    digit_used[0] = -1;
    for (int digit : divisors) {
        if (digit > target || digit_used[target]) break;
        for (int sum = target; sum >= digit; --sum)
            if (!digit_used[sum] && digit_used[sum - digit]) digit_used[sum] = digit;
    }
    std::printf(" witness");
    for (int sum = target; sum > 0; sum -= digit_used[sum]) {
        assert(digit_used[sum] > 0);
        std::printf(" %d", digit_used[sum]);
    }
    std::putchar('\n');
}

int main() {
    constexpr int limit = 100000000;
    std::vector<unsigned short> factor(limit / 2);
    for (int p = 3; p <= limit / p; p += 2)
        if (!factor[p / 2])
            for (int n = p * p; n < limit; n += 2 * p)
                if (!factor[n / 2]) factor[n / 2] = p;

    int rows = 0, bases = 0, pairs = 0, off = 0, multi = 0, half = 0;
    int no_window = 0, no_window_pairs = 0, outside_window = 0;
    int gcd_bases = 0, even_bases = 0, odd_bases = 0, short_odd_bases = 0;
    Integer all_holes = 0, gcd_holes = 0, even_holes = 0;
    Integer odd_holes = 0, short_odd_holes = 0;
    int inside_gcd = 0, inside_even = 0, inside_odd = 0;
    int nearest_raw = limit, nearest_gcd = limit, nearest_even = limit, nearest_odd = limit;
    int last_raw = 0, last_gcd = 0, last_even = 0, last_odd = 0;
    int largest_gcd = 0, least_excess = limit, min_d = limit, max_window = 0;
    int exact_center = 0, max_excess = 0;
    int gap_free_rows = 0, broad_rows = 0, broad_missing_rows = 0, broad_d = limit;
    Integer broad_pairs = 0, broad_missing = 0;
    Integer nondivisor_pairs = 0, coprime_pairs = 0;
    int nondivisor_missing = 0, coprime_missing = 0;
    std::vector<int> divisors, primes;
    for (int c = 3; c < limit; c += 2) {
        int n = c;
        Integer sigma = 1;
        while (n > 1) {
            const int p = factor[n / 2] ? factor[n / 2] : n;
            Integer geometric = 1;
            do {
                geometric = geometric * p + 1;
                n /= p;
            } while (n % p == 0);
            sigma *= geometric;
        }
        const Integer deficiency = 2LL * c - sigma;
        if (deficiency < 1 || 3 * deficiency >= sigma) continue;
        const int upper = (sigma - 1) / deficiency;
        if (upper * (deficiency + 1) <= sigma) continue;
        ++rows;

        divisors.clear();
        for (int k = 1; k <= c / k; k += 2) {
            if (c % k != 0) continue;
            divisors.push_back(k);
            if (k != c / k) divisors.push_back(c / k);
        }
        std::sort(divisors.begin(), divisors.end());
        assert(divisors.back() == c);
        divisors.pop_back();
        int total = 0, gap = 0;
        for (int k : divisors) {
            gap = std::max(gap, k - total);
            total += k;
        }
        assert(total == c - deficiency);
        half += 2 * gap > deficiency;
        if (gap > deficiency) continue;
        ++gap_free_rows;

        const int lower = sigma / (deficiency + 1) + 1;
        const int least_odd = lower + (lower % 2 == 0);
        const int greatest_odd = upper - (upper % 2 == 0);
        if (least_odd > greatest_odd) continue;
        ++broad_rows;
        broad_pairs += (greatest_odd - least_odd) / 2 + 1;
        broad_d = std::min(broad_d, static_cast<int>(deficiency));
        assert(sigma - deficiency * least_odd <= total / 2);
        primes.clear();
        for (int a = greatest_odd; a >= least_odd; a -= 2) {
            nondivisor_pairs += c % a != 0;
            coprime_pairs += std::gcd(a, c) == 1;
            if (factor[a / 2] || c % a == 0) continue;
            primes.push_back(a);
        }

        const int ceiling = total / 2;
        const auto sums = proper_sums(divisors, ceiling);
        const bool has_window = sums.back().second == ceiling;
        // Complementation about total / 2 gives [window, total - window].
        const int window = has_window ? sums.back().first : ceiling + 1;

        const int d = deficiency;
        const int g = std::gcd(2 * c, static_cast<int>(sigma));
        const Progression raw{1, 0}, gcd{g, 0}, even{std::lcm(2, g), 0};
        const Progression odd{2 * d, static_cast<int>((sigma - d) % (2 * d))};
        const int short_ceiling = (sigma - 1) / (d + 1);
        Holes raw_fringe, gcd_fringe, even_fringe, odd_fringe, short_odd_fringe;
        int previous = -1;
        for (const auto& [low, high] : sums) {
            raw_fringe.add(previous + 1, low - 1, raw);
            gcd_fringe.add(previous + 1, low - 1, gcd);
            even_fringe.add(previous + 1, low - 1, even);
            odd_fringe.add(previous + 1, low - 1, odd);
            short_odd_fringe.add(previous + 1, std::min(low - 1, short_ceiling), odd);
            previous = high;
        }
        raw_fringe.add(previous + 1, ceiling, raw);
        gcd_fringe.add(previous + 1, ceiling, gcd);
        even_fringe.add(previous + 1, ceiling, even);
        odd_fringe.add(previous + 1, ceiling, odd);
        short_odd_fringe.add(previous + 1, std::min(ceiling, short_ceiling), odd);
        assert(raw_fringe.last == (has_window ? window - 1 : ceiling));

        broad_missing += short_odd_fringe.count;
        broad_missing_rows += short_odd_fringe.count != 0;
        for (const auto& [low, high] : short_odd_fringe.intervals) {
            for (int e = low; e <= high; e += odd.step) {
                const int a = (sigma - e) / d;
                assert(e > 0 && e < a && a % 2 == 1 && a >= least_odd && a <= greatest_odd);
                assert(factor[a / 2] || c % a == 0);
                nondivisor_missing += c % a != 0;
                coprime_missing += std::gcd(a, c) == 1;
                if (broad_missing <= 40)
                    std::printf("short lattice hole C %d a %d E %d d %d gcd %d composite %d divides base %d\n",
                                c, a, e, d, g, factor[a / 2] != 0, c % a == 0);
            }
        }
        if (primes.empty()) continue;
        ++bases;
        multi += primes.size() > 1;
        no_window += !has_window;
        if (has_window) max_window = std::max(max_window, window);
        else std::printf("no central window C %d d %lld R %d\n", c, deficiency, total);
        all_holes += raw_fringe.count;
        gcd_holes += gcd_fringe.count;
        even_holes += even_fringe.count;
        odd_holes += odd_fringe.count;
        short_odd_holes += short_odd_fringe.count;
        gcd_bases += gcd_fringe.count != 0;
        even_bases += even_fringe.count != 0;
        odd_bases += odd_fringe.count != 0;
        short_odd_bases += short_odd_fringe.count != 0;
        last_raw = std::max(last_raw, raw_fringe.last);
        last_gcd = std::max(last_gcd, gcd_fringe.last);
        last_even = std::max(last_even, even_fringe.last);
        last_odd = std::max(last_odd, odd_fringe.last);
        largest_gcd = std::max(largest_gcd, g);
        min_d = std::min(min_d, d);

        for (int a : primes) {
            ++pairs;
            off += (a + 1) * deficiency <= sigma;
            const int e = sigma - a * deficiency;
            assert(e > 0 && e < a && e <= ceiling);
            assert(odd.first(e) == e && even.first(e) == e);
            const auto next = std::upper_bound(sums.begin(), sums.end(), Interval{e, limit});
            assert(next != sums.begin() && std::prev(next)->second >= e);
            no_window_pairs += !has_window;
            outside_window += e < window;
            exact_center += e == ceiling;
            least_excess = std::min(least_excess, e);
            max_excess = std::max(max_excess, e);
            inside_gcd += e < gcd_fringe.last;
            inside_even += e < even_fringe.last;
            inside_odd += e < odd_fringe.last;
            if (e < window) {
                std::printf("outside window C %d a %d E %d L %d d %d gcd %d last gcd %d last even %d last odd %d",
                            c, a, e, window, d, g, gcd_fringe.last, even_fringe.last, odd_fringe.last);
                print_witness(divisors, e);
            }

            const auto distance = [&](const char* label, const Holes& holes,
                                      Progression progression, int& record) {
                const int away = holes.distance(e, progression);
                if (away < record) {
                    record = away;
                    std::printf("nearest %s distance %d C %d a %d E %d d %d gcd %d\n",
                                label, away, c, a, e, d, g);
                }
            };
            distance("integer", raw_fringe, raw, nearest_raw);
            distance("gcd", gcd_fringe, gcd, nearest_gcd);
            distance("even gcd", even_fringe, even, nearest_even);
            distance("odd multiplier", odd_fringe, odd, nearest_odd);
        }
    }

    std::printf("candidate bases %d eligible bases %d pairs %d off-floor %d multi %d above half proper gap %d\n",
                rows, bases, pairs, off, multi, half);
    std::fflush(stdout);
    assert(rows == 827 && pairs == 6726 && off == 6623 && multi == 110 && half == 0);
    std::printf("no window bases %d pairs %d outside window %d max L %d\n",
                no_window, no_window_pairs, outside_window, max_window);
    std::printf("base minima d %d E %d max E %d max gcd %d pairs at floor(R/2) %d\n",
                min_d, least_excess, max_excess, largest_gcd, exact_center);
    std::printf("lower-half holes integer %lld gcd %lld even gcd %lld odd multiplier %lld short odd multiplier %lld\n",
                all_holes, gcd_holes, even_holes, odd_holes, short_odd_holes);
    std::printf("bases with holes gcd %d even gcd %d odd multiplier %d short odd multiplier %d\n",
                gcd_bases, even_bases, odd_bases, short_odd_bases);
    std::printf("largest holes integer %d gcd %d even gcd %d odd multiplier %d\n",
                last_raw, last_gcd, last_even, last_odd);
    std::printf("pairs below last hole gcd %d even gcd %d odd multiplier %d\n",
                inside_gcd, inside_even, inside_odd);
    std::printf("minimum distances integer %d gcd %d even gcd %d odd multiplier %d\n",
                nearest_raw, nearest_gcd, nearest_even, nearest_odd);
    std::printf("all odd multipliers gap-free rows %d bases %d pairs %lld bases with holes %d pairs missing %lld min d %d\n",
                gap_free_rows, broad_rows, broad_pairs, broad_missing_rows, broad_missing, broad_d);
    std::printf("odd multipliers not dividing C pairs %lld missing %d coprime pairs %lld missing %d\n",
                nondivisor_pairs, nondivisor_missing, coprime_pairs, coprime_missing);
}
