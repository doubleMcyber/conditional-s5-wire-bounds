# SPDX-License-Identifier: Apache-2.0
"""Finite and arithmetic facts behind steps 8 to 21 of Section 10.

Everything is exact integer or rational arithmetic. Logarithms have base
two and are compared through integer powers. Run without arguments for the
positive checks. The arguments drop-cross and drop-equal introduce a
deliberate error that must raise an AssertionError.
"""
from fractions import Fraction as Q
from itertools import product
from math import factorial
import sys

MODE = sys.argv[1] if len(sys.argv) > 1 else ""
assert MODE in ("", "drop-cross", "drop-equal"), MODE


def bits_msb(a, n):
    return [(a >> (n - 1 - j)) & 1 for j in range(n)]


# Step 8: a binary search over D+1 counts with D <= 2^d cutoffs.
for d in range(1, 65):
    D = 2 ** d
    assert ((D + 1) - 1).bit_length() <= d + 1 <= 2 * d  # ceil(log2(D+1))
print("step 8: ceil(log(D+1)) <= d+1 <= 2d for D <= 2^d, d=1..64")

# Steps 9-10: round factor, tail and light-cell arithmetic.
for p in (Q(0), Q(1, 7), Q(1, 3), Q(1, 2)):
    assert (1 - p) * Q(1, 2) + p <= Q(3, 4)
assert 3 ** 8 < 2 ** 13 and Q(3 ** 8, 2 ** 14) < Q(1, 2)
for t in range(16, 4097, 8):
    r = t // 8
    # 2^{r/4}(3/4)^r <= 2^{-r/8}, raised to the eighth power.
    assert 2 ** (2 * r) * 3 ** (8 * r) * 2 ** r <= 4 ** (8 * r)
    assert 2 * r - t // 2 == -(t // 4)  # 4^r 2^{-t/2} = 2^{-t/4}
print("steps 9-10: round factor 3/4, 3^8<2^13, tail 2^{-t/64}, light mass 2^{-t/4},"
      " t=16..4096")

# Step 11: rectangle bound (A8) at k=2, t=2, squared, in integers.
k, t = 2, 2
rows = list(product((0, 1), repeat=k * t))


def X(u, v):
    return [sum(u[i * t + j] * v[i * t + j] for j in range(t)) % 2 for i in range(k)]


SIGN = {}
for J in ((0,), (1,), (0, 1)):
    SIGN[J] = [[(-1) ** (sum(X(u, v)[i] for i in J) % 2) for v in rows] for u in rows]


def subcubes():
    for pattern in product((0, 1, None), repeat=k * t):
        yield [i for i, u in enumerate(rows)
               if all(p is None or p == b for p, b in zip(pattern, u))]


def lcg_sets(seed, n):
    x = seed
    for _ in range(n):
        x = (1103515245 * x + 12345) % 2 ** 31
        mask = x & 0xFFFF
        yield [i for i in range(16) if (mask >> i) & 1]


families = list(subcubes())
rects = 0
for Uset in families + list(lcg_sets(1, 300)):
    for Vset in families[::7] + list(lcg_sets(Uset[0] + 2 if Uset else 2, 12)):
        if not Uset or not Vset:
            continue
        for J, M in SIGN.items():
            S = sum(M[a][b] for a in Uset for b in Vset)
            assert S * S * 2 ** (t * len(J)) <= 256 * len(Uset) * len(Vset)
        rects += 1
print(f"step 11: squared rectangle bound (A8) on {rects} rectangles, k=t=2, all J")

# Step 12: (1+x)^k - 1 <= 2kx for 0 <= kx <= 1, and the support bound.
for kk in range(2, 65, 2):
    for j in range(0, 40):
        x = Q(1, 2 ** j)
        if kk * x <= 1:
            assert (1 + x) ** kk - 1 <= 2 * kk * x
for tt in range(16, 257, 8):
    assert Q(2, 2 ** (tt // 8)) <= Q(1, 2)  # 2k 2^{-t/4} at k = 2^{t/8}
print("step 12: (1+x)^k-1 <= 2kx on the grid, 2k2^{-t/4} <= 1/2 for k <= 2^{t/8}, t >= 16")

# Step 16: prefix comparison of ranks, most significant bit first.
pairs = 0
for n in range(1, 6):
    for a in range(2 ** n):
        for b in range(2 ** n):
            A, B = bits_msb(a, n), bits_msb(b, n)
            total = 0 if MODE == "drop-equal" else int(a == b)
            for j in range(n):
                total += int(A[:j] == B[:j]) * A[j] * (1 - B[j])
            assert total == int(a >= b), f"{MODE}: a={a}, b={b}, n={n}"
            pairs += 1
print(f"step 16: [a>=b] = [a=b] + sum of first-difference terms on {pairs} rank pairs")

# Step 17: integer weights with unit margin and |w_i| <= s! for small tops.
def realized(n, bound):
    found = {}
    for w in product(range(-bound, bound + 1), repeat=n + 1):
        table = []
        for z in product((0, 1), repeat=n):
            score = w[0] + sum(wi * zi for wi, zi in zip(w[1:], z))
            if score == 0:
                break
            table.append(1 if score < 0 else 0)
        else:
            found.setdefault(tuple(table), w)
    return found


two = realized(2, factorial(3))
assert len(two) == 14 and set(two) == set(realized(2, 12))
three = realized(3, 5)
assert len(three) == 104 and set(three) == set(realized(3, 7))
print("step 17: n=2 tops, 14 functions within |w|<=3!=6 (none new at 12);"
      " n=3, 104 within |w|<=5<4!=24 (none new at 7)")

# Step 18: translation identity (A12) for H_k.
def H(x, y):
    return (-1) ** (bin(x & y).count("1") % 2)


def dot(x, y):
    return bin(x & y).count("1")


quads = 0
for kk in (2, 3):
    for x, y, a, b in product(range(2 ** kk), repeat=4):
        e = dot(a, y) + dot(x, b) + (0 if MODE == "drop-cross" else dot(a, b))
        assert H(x, y) == (-1) ** (e % 2) * H(x ^ a, y ^ b), (
            f"{MODE}: (x,y,a,b)=({x},{y},{a},{b}), k={kk}")
        quads += 1
print(f"step 18: translation identity (A12) on {quads} quadruples, k=2,3")

# Step 18, explicit sizes: q, R, B and the two logarithms, T = 2sk.
grid = 0
for s in list(range(1, 41)) + [100, 1000, 4097]:
    for kk in range(2, 41, 2):
        T = 2 * s * kk
        assert T >= 4
        for beta in (Q(1, 2), Q(1, 3), Q(1, 8), Q(1, 1000), Q(3, 10 ** 6)):
            q = (2 * s * (kk + 2) * beta.denominator + beta.numerator - 1) // beta.numerator
            assert q <= 8 * s * kk / beta
            R = 1 + (s - 1) * (kk + 2) * q
            assert R <= 17 * s * s * kk * kk / beta
            Bval = max(2, (2 * s * factorial(s) * (kk + 2)).bit_length())
            # ceil(log2(1 + n)) equals the bit length of n for n >= 1.
            assert 2 ** (Bval - 3) <= T ** (s + 1) or Bval <= 3  # B <= 3+(s+1)log T
            assert Bval <= T * T
            assert 2 * R / beta <= (T / beta) ** 4  # log(2R/beta) <= 4 log(T/beta)
            grid += 1
assert 16 * 64 * Q(3, 2) * 25 * 7 == 268800
print(f"step 18: q, R, B and log bounds on {grid} grid points; 16*64*(3/2)*25*7 = 268800")

# Steps 19-20: the parameter chain with m = 2^L, alpha = 2^{-j}, K=2, D*=4.
K, Dstar = 2, 4
L0 = next(L for L in range(2, 2000, 2) if 2 ** (L // 2) >= 2560 * Dstar * L ** 17)
chains = 0
for L in range(L0, L0 + 41, 2):
    m = 2 ** L
    for j in range(1, L // 48 + 1):  # m^{-1/48} <= alpha = 2^{-j} <= 1/2
        M = 1 + j  # log(2/alpha)
        assert M <= L
        Astar = 2 ** (24 * j) * M ** 4 * L ** 12
        k = K * Astar + (K * Astar) % 2  # least even integer >= K A*
        assert K * Astar <= k < K * Astar + 2 <= Dstar * Astar <= Dstar * 2 ** (L // 2) * L ** 16
        assert m >= 80 * k * 32 * L  # m/(80k) >= 32 L
        t = 8 * (m // (80 * k))
        assert 20 * k * t >= m and 10 * k * t <= m and t >= 128 * L and t % 8 == 0
        assert k <= m and L <= t // 8  # k <= m <= 2^{t/8}
        # eps = 2^{-t/64} + (k+1) 2^{-t/4} <= m^{-2} + (m+1) m^{-32} <= 2 m^{-2} <= alpha/2
        assert t >= 128 * L and t // 4 >= 32 * L
        assert (m + 1) * m ** 2 <= m ** 32 and 4 * 2 ** j <= m ** 2
        s_max = m * m + 1  # W <= t^2/64 <= m^2 gives s = W+1 <= m^2+1
        assert t * t // 64 <= m * m
        T = 2 * s_max * k
        assert T <= m ** 5 and T * 2 ** (j + 1) <= m ** 7  # log T <= 5L, log(T/beta) <= 7L
        assert (2 ** (j + 2)) ** 2 <= (2 ** (j + 1)) ** 3  # log(2/beta) <= 3M/2
        assert Q(t * t, 64) >= Q(m * m, 25600 * k * k)
        chains += 1
print(f"steps 19-20: parameter chain at K=2 on {chains} (m, alpha) pairs, log m from {L0}"
      f" to {L0 + 40}")

# Step 21: alpha = m^{-1/144}; 48/144 = 1/3 and 2 - 1/3 = 5/3, log powers 8 + 24 = 32.
assert Q(48, 144) == Q(1, 3) and 2 - Q(48, 144) == Q(5, 3) and 8 + 24 == 32
print("step 21: alpha^48 = m^{-1/3}, exponent 5/3, log power 32")
