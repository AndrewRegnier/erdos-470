set -eu
g=${GMP_DIR:-/tmp/r7build/gmp-6.3.0}
clang++ -O3 -std=c++17 -I"$g" sevenbox.cpp "$g/.libs/libgmpxx.a" "$g/.libs/libgmp.a" -o /tmp/r7build/solver
