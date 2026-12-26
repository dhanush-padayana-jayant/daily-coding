// Day 4 - C++: templates, binary search and lower_bound from scratch.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>

// First index i with v[i] >= x (v.size() if none). Same contract as std::lower_bound.
template <typename T>
std::size_t lower_bound_idx(const std::vector<T>& v, const T& x) {
    std::size_t lo = 0, hi = v.size();
    while (lo < hi) {
        std::size_t mid = lo + (hi - lo) / 2;
        if (v[mid] < x) lo = mid + 1; else hi = mid;
    }
    return lo;
}

template <typename T>
int binary_search_idx(const std::vector<T>& v, const T& x) {
    std::size_t i = lower_bound_idx(v, x);
    return (i < v.size() && !(x < v[i])) ? static_cast<int>(i) : -1;
}

int main() {
    std::vector<int> a{1, 3, 3, 5, 8, 13};
    assert(binary_search_idx(a, 8) == 4);
    assert(binary_search_idx(a, 4) == -1);
    assert(lower_bound_idx(a, 3) == 1);
    assert(lower_bound_idx(a, 100) == a.size());
    for (int x = -2; x < 20; ++x)  // cross-check against the standard library
        assert(lower_bound_idx(a, x) == std::size_t(std::lower_bound(a.begin(), a.end(), x) - a.begin()));
    std::vector<std::string> w{"apple", "kiwi", "mango"};
    assert(binary_search_idx(w, std::string("kiwi")) == 1);
    std::cout << "Day 4: all tests passed\n";
}
