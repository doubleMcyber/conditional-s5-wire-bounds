# SPDX-License-Identifier: Apache-2.0
"""Finite facts for the distributional bound on uniform A5 words (Section 10).

Permutations of {1,...,5} are tuples (p(1),...,p(5)). A product g h acts
rightmost first, (g h)(x) = g(h(x)). Letters are the even permutations in
lexicographic tuple order, indexed from zero and coded by six bits, least
significant first. The target is F(p) = [p(1) < p(2)].

Run without arguments for the positive checks. Each of the arguments
false-uniform, wrong-inverse and one-letter introduces a deliberate error
that must raise an AssertionError.
"""
from itertools import permutations, product
import sys

MODE = sys.argv[1] if len(sys.argv) > 1 else ""
assert MODE in ("", "false-uniform", "wrong-inverse", "one-letter"), MODE


def parity(p):
    seen, odd = set(), 0
    for i in range(5):
        if i in seen:
            continue
        j, length = i, 0
        while j not in seen:
            seen.add(j)
            j = p[j] - 1
            length += 1
        odd ^= (length - 1) & 1
    return odd


def compose(g, h):
    return tuple(g[h[x] - 1] for x in range(5))


def inverse(g):
    out = [0] * 5
    for x in range(5):
        out[g[x] - 1] = x + 1
    return tuple(out)


def cycles(*cs):
    p = list(range(1, 6))
    for c in cs:
        for a, b in zip(c, c[1:] + c[:1]):
            p[a - 1] = b
    return tuple(p)


def comm(u, v):
    return compose(compose(inverse(u), inverse(v)), compose(u, v))


def label(p):
    return 1 if p[0] < p[1] else 0


E = (1, 2, 3, 4, 5)
G = [p for p in permutations(E) if parity(p) == 0]
assert len(G) == 60 and G == sorted(G)
INDEX = {g: i for i, g in enumerate(G)}
for g in G:
    for h in G:
        assert compose(g, h) in INDEX
MUL = [[INDEX[compose(g, h)] for h in G] for g in G]
INV = [INDEX[inverse(g)] for g in G]
ID = INDEX[E]
LAB = [label(g) for g in G]


def code(i):
    return tuple((i >> b) & 1 for b in range(6))


def decode(bits):
    return sum(bit << b for b, bit in enumerate(bits))


legal = [bits for bits in product((0, 1), repeat=6) if decode(bits) < 60]
assert len(legal) == 60
assert all(decode(code(i)) == i for i in range(60))
# Products act rightmost first: (12)(34)(123) sends 1 to 1 and 2 to 4.
assert compose(cycles((1, 2), (3, 4)), cycles((1, 2, 3)))[:2] == (1, 4)
print("A5 letters 60, legal six-bit codes 60 of 64, code round trip checked")

# Balance by right multiplication by H = (12)(34), which swaps p(1), p(2).
H = cycles((1, 2), (3, 4))
iH = INDEX[H]
assert all(LAB[MUL[i][iH]] == 1 - LAB[i] for i in range(60))
true_ranks = [i for i in range(60) if LAB[i]]
assert len(true_ranks) == 30


def runs(xs):
    out, start = [], xs[0]
    for a, b in zip(xs, xs[1:] + [None]):
        if b != a + 1:
            out.append(f"{start}-{a}")
            if b is not None:
                start = b
    return out


print("label balanced by right H, true ranks", " ".join(runs(true_ranks)))

# One letter, free raw outputs, constants and one-wire complements.
scores = {}
for b in range(6):
    agree = sum(1 for i in range(60) if ((i >> b) & 1) == LAB[i])
    scores[(b, 0)] = agree
    scores[(b, 1)] = 60 - agree
best = max(max(scores.values()), 30)
free = max(scores[(b, 0)] for b in range(6))
bit1 = scores[(1, 0)]
ones = sum(1 for i in range(60) if (i >> 1) & 1)
both = sum(1 for i in true_ranks if (i >> 1) & 1)
assert (bit1, ones, both, free, best) == (34, 30, 17, 34, 44)
assert scores[(5, 1)] == best
print(f"m=1: bit 1 is one at {both} true ranks and {ones} ranks, agreement {bit1}/60"
      f" with W=0; complement of bit 5 (one wire) {best}/60")
if MODE == "one-letter":
    # The claim W >= m fails at m = 1 when a raw input may be the output.
    assert free <= 30, f"one-letter: raw bit 1 as output agrees on {free}/60 at m=1, W=0"

# Two letters: the label is fair given either letter alone.
for a in range(60):
    assert sum(LAB[MUL[a][b]] for b in range(60)) == 30
    assert sum(LAB[MUL[b][a]] for b in range(60)) == 30
print("m=2: label fair given either letter, all 120 conditionings")


def sampling(m, controls, pin_left=False):
    """Check (A2) and (A3) for each control string c in G^m."""
    lefts = [ID] if pin_left else range(60)
    count = 0
    for c in controls:
        cprod = ID
        for x in c:
            cprod = MUL[cprod][x]
        z = None
        if cprod == ID:
            z = 0
        elif cprod == iH:
            z = 1
        seen = set()
        for r0 in lefts:
            for inner in product(range(60), repeat=m - 1):
                r = (r0,) + inner + (ID,)
                g = tuple(MUL[MUL[r[j]][c[j]]][INV[r[j + 1]]] for j in range(m))
                p = ID
                for x in g:
                    p = MUL[p][x]
                assert p == MUL[r0][cprod]
                if z is not None:
                    assert LAB[p] == LAB[r0] ^ z
                seen.add(g)
                count += 1
        assert len(seen) == 60 ** m, (
            f"{MODE}: image of the masks for c={c} has {len(seen)} words, not {60 ** m}")
    return count


if MODE == "false-uniform":
    sampling(2, [(ID, iH)], pin_left=True)

masks1 = sampling(1, [(x,) for x in range(60)])
pairs = [(a, b) for a in range(60) for b in range(60)]
masks2 = sampling(2, pairs)
triples = [(a, (7 * a + 3) % 60, (11 * a + 5) % 60) for a in range(0, 60, 4)]
triples += [(ID, ID, ID), (ID, ID, iH), (iH, iH, iH)]
masks3 = sampling(3, triples)
print(f"sampling identity: m=1 all 60 controls ({masks1} masks), m=2 all 3600 controls"
      f" ({masks2} masks), m=3 {len(triples)} controls ({masks3} masks)")

# Averaging: mean success over masks equals uniform-word success for every c.
def predictor(g):
    return ((g[0] >> 1) & 1) ^ ((g[1] >> 3) & 1) ^ (1 if g[0] == g[1] else 0)


uniform = sum(1 for g in product(range(60), repeat=2)
              if predictor(g) == LAB[MUL[g[0]][g[1]]])
for c in pairs[::37] + [(ID, ID), (ID, iH)]:
    s = 0
    for r0 in range(60):
        for r1 in range(60):
            g = (MUL[MUL[r0][c[0]]][INV[r1]], MUL[r1][c[1]])
            s += predictor(g) == LAB[MUL[g[0]][g[1]]]
    assert s == uniform
print(f"averaging over masks reproduces the uniform success {uniform}/3600 for 99 controls")

# Commutators (A4) and the four-letter word.
A = cycles((1, 3), (2, 4))
B = cycles((1, 2, 3))
D = cycles((1, 4), (2, 3))
assert all(x in INDEX for x in (A, B, D, H))
binv = inverse(B)
assert compose(compose(binv, A), B) == D  # B^{-1} A B = D
assert compose(compose(binv, D), B) == H  # B^{-1} D B = H
assert comm(A, B) == H and comm(D, B) == A
assert compose(A, D) == H and compose(D, H) == A


def power(g, e):
    return g if e else E


def inner(u, a, b):
    first_b = power(B, b) if MODE == "wrong-inverse" else power(binv, b)
    word = [power(inverse(u), a), first_b, power(u, a), power(B, b)]
    p = E
    for x in word:
        p = compose(p, x)
    return word, p


for u in (A, D):
    for a, b in product((0, 1), repeat=2):
        word, p = inner(u, a, b)
        assert p == (comm(u, B) if a and b else E), f"{MODE}: inner word at {(a, b)}"
print("[A,B]=H, [D,B]=A, AD=H, DH=A, four-letter words for U=A,D")


def nested(k, t, u, v, y):
    letters, controls = [], []
    for i in range(k):
        block, block_controls = [], []
        for j in range(t):
            w, _ = inner(D, u[i][j], v[i][j])
            block += w
            block_controls += [("u", i, j), ("v", i, j), ("u", i, j), ("v", i, j)]
        tail_minus = [power(binv, y[i])] + [E] * (t - 1)
        tail_plus = [power(B, y[i])] + [E] * (t - 1)
        tail_controls = [("y", i)] + [None] * (t - 1)
        letters += block + tail_minus + block + tail_plus
        controls += block_controls + tail_controls + block_controls + tail_controls
    return letters, controls


cases = 0
for k, t in ((2, 1), (2, 2), (2, 3), (4, 1)):
    for bits in product((0, 1), repeat=2 * k * t + k):
        u = [bits[i * t:(i + 1) * t] for i in range(k)]
        v = [bits[k * t + i * t:k * t + (i + 1) * t] for i in range(k)]
        y = bits[2 * k * t:]
        letters, controls = nested(k, t, u, v, y)
        assert len(letters) == 10 * k * t == len(controls)
        assert all(x in INDEX for x in letters)
        p = E
        for x in letters:
            p = compose(p, x)
        X = [sum(u[i][j] * v[i][j] for j in range(t)) % 2 for i in range(k)]
        Z = sum(X[i] * y[i] for i in range(k)) % 2
        assert p == (H if Z else E)
        cases += 1
print(f"nested word: H^Z on all {cases} assignments for (k,t)=(2,1),(2,2),(2,3),(4,1),"
      " 10kt letters, all even")

# Each position depends on at most one control bit.
k, t = 2, 3
seen_values = {}
for bits in product((0, 1), repeat=2 * k * t + k):
    u = [bits[i * t:(i + 1) * t] for i in range(k)]
    v = [bits[k * t + i * t:k * t + (i + 1) * t] for i in range(k)]
    y = bits[2 * k * t:]
    letters, controls = nested(k, t, u, v, y)
    for pos, (x, c) in enumerate(zip(letters, controls)):
        if c is None:
            val = None
        elif c[0] == "u":
            val = u[c[1]][c[2]]
        elif c[0] == "v":
            val = v[c[1]][c[2]]
        else:
            val = y[c[1]]
        prev = seen_values.setdefault((pos, val), x)
        assert prev == x
print(f"each of the {10 * k * t} positions depends on at most one control")
