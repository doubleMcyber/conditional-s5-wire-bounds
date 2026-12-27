# SPDX-License-Identifier: Apache-2.0
"""Literal projections, nested slots and an exact three-level circuit example."""
from itertools import permutations, product
import sys


def projections(mode):
    vertices = tuple(range(1, 6))
    perms = list(permutations(vertices))
    code = {g: format(i ^ (i >> 1), "07b") for i, g in enumerate(perms)}
    decode = {v: k for k, v in code.items()}
    assert len(decode) == 120
    A, B = (3, 2, 1, 4, 5), (2, 1, 4, 3, 5)
    C = (3, 4, 1, 2, 5)
    I = vertices


    def compose(g, h):
        return tuple(g[v-1] for v in h)


    def swap(s, t):
        return tuple(t if i == s else s if i == t else i for i in vertices)


    def row(v, g):
        return g.index(v)+1


    def balanced(bits, p):
        level = 1
        while len(bits) > 1:
            bits = tuple((a & b) if level == p else (a ^ b)
                         for a, b in zip(bits[::2], bits[1::2]))
            level *= 2
        return bits[0]


    assert compose(A, A) == compose(B, B) == compose(C, C) == I
    assert compose(A, B) == (2, 3, 4, 1, 5)
    assert row(1, compose(A, B)) == 4
    for x, y in product(range(2), repeat=2):
        a, b = (I, A)[x], (I, B)[y]
        seq = (a, a, b, b) if mode == "wrong-order" else (a, b, a, b)
        perm = I
        for h in seq:
            perm = compose(perm, h)
        assert perm == (I, C)[x & y], "incorrect one-pair word"

    tot = 0
    for m in (2, 4, 8):
        for p in (1, 2, 4):
            if p > m//2:
                continue
            for x in product((0, 1), repeat=m):
                par = [sum(x[i:i+p]) % 2 for i in range(0, m, p)]
                f = sum(a*b for a, b in zip(par[::2], par[1::2])) % 2
                assert balanced(x, p) == f
                letters = []
                for i in range(0, m, 2*p):
                    section = []
                    for j in range(i, i+2*p):
                        g = A if j < i+p else B
                        word = "".join((v, w)[x[j]] for v, w in zip(code[I], code[g]))
                        section.append(decode[word])
                    letters += section*2
                assert len(letters) == 2*m
                g = I
                paths = list(vertices)
                for letter in letters + [I, I, I]:
                    g = compose(g, letter)
                    paths = [row(v, letter) for v in paths]
                    assert paths == [row(v, g) for v in vertices]
                assert g == (C if f else I)
                assert all((compose(g, t) == t) == (f == 0) for t in perms)
                for s, t in product(vertices, repeat=2):
                    start = s if mode == "wrong-source" else row(s, swap(s, 1))
                    end = row(paths[start-1], swap(1, t))
                    assert (end == t) == (f == 0), (s, t, x, end, f)
                tot += 1
    print(f"{tot} projected inputs, {120*tot} prescribed targets, {25*tot} endpoint checks")

    # Enumerate all two-round, nested choices on 16 positions. A group may empty
    # through deletion. Unique surviving indices must still refer to the old block.
    groups = [(None, 2*i, 2*i+1) for i in range(8)]
    scenarios = 0
    for first in product(*groups):
        for choice in product(range(2), repeat=4):
            last = [first[2*j+v] for j, v in enumerate(choice)]
            assert all(s is None or s//4 == j for j, s in enumerate(last))
            scenarios += 1
    print(f"{scenarios} nested group selections without compaction")


# The eight blocks in the following circuit each have sixteen inputs.
P, B = 16, 8
XI, ZETA, PARTNER = 2*P+1, 6*P+1, 4*P+4
OFFSET = (1, 1, 1, 0, 1, 1, 0, 1)


def cube(n):
    return product((0, 1), repeat=n)


def ip(bits):
    return sum(x*y for x, y in zip(bits[::2], bits[1::2])) % 2


def projected(raw):
    return ip([sum(raw[j:j+P]) % 2 for j in range(0, P*B, P)])


def build(mode):
    # Gate triples (name, intercept, list of (source, weight)); a raw key is int.
    low, mid = [], []
    for j in range(B):
        for t in range(1, P+1):
            low.append(((j, t), -t, [(j*P+i, 1) for i in range(P)]))
    low += [("not", 0, [(XI, -1)]), ("and", -2, [(XI, 1), (PARTNER, 1)])]
    out = []
    for mask in cube(B//2):
        # Impose even-block parity vector = mask by a penalty of five per mismatch.
        for cut in range(1, sum(mask)+1):
            edges = []
            for i, bit in enumerate(mask):
                for t in range(1, P+1):
                    alt = 1 if t % 2 else -1
                    edges.append(((2*i, t), 5*(2*bit-1)*alt))
                    if bit:
                        edges.append(((2*i+1, t), alt))
            name = ("mask", mask, cut)
            mid.append((name, -5*sum(mask)-cut, edges))
            out.append((name, 30 if cut % 2 else -30))
    # Two repeated raw occurrences cancel with an earlier negative literal.
    if mode != "omit-skip":
        out += [(XI, 45), (XI, -30)]
    out += [("not", 15), (ZETA, 5), ("and", 3)]
    top = [("top", -45, out)]
    return low, mid, top


def evaluate(layers, raw):
    vals = dict(enumerate(raw)) if isinstance(raw, list) else dict(raw)
    for layer in layers:
        for name, bias, edges in layer:
            score = bias + sum(w*vals[s] for s, w in edges)
            vals[name] = int(score >= 0)
    return vals["top"], score


def substitute(gate, rules):
    # A rule is (constant, coefficient, variable) for a constant or a signed literal.
    name, bias, edges = gate
    weights = {}
    for s, w in edges:
        c, a, x = rules.get(s, (0, 1, s))
        bias += w*c
        if a:
            weights[x] = weights.get(x, 0) + w*a
    return name, bias, [(s, w) for s, w in weights.items() if w]


def classify(gate, live, raw):
    name, bias, edges = gate
    args = [(s, w) for s, w in edges if s in live]
    bias += sum(raw[s]*w for s, w in edges if s not in live)
    low = bias + sum(min(0, w) for _, w in args)
    high = bias + sum(max(0, w) for _, w in args)
    if low >= 0 or high < 0:
        return (int(low >= 0), 0, None), set()
    if len(args) > 1:
        return None, {s for s, _ in args}
    x, w = args[0]
    return (int(w < 0), 1 if w > 0 else -1, x), set()


def audit(mode, edge_case):
    original = build(mode)
    low, mid, top = original
    wires = sum(len(g[2]) for layer in original for g in layer)
    if mode == "good":
        assert (wires, sum(map(len, original))) == (5416, 163)
    # H=128. At rank t in any block, each increment is 1/(32 sqrt(t)).
    # No column reaches 1/2 before the last of its 16 count gates. Only t=1
    # does so there. For t>=2 the total stays below 1/2 even after not and and,
    # since 1/(2 sqrt(2)) + 3/128 < 1/2 (square after subtracting 3/128).
    assert 128**2 < 8*(64-3)**2
    closed = set(range(0, P*B, P))
    marks = {j*P+1 for j in range(B)}
    if edge_case:
        marks.remove(4*P+1)
        marks.add(PARTNER)
    else:
        marks.remove(1)
        marks.add(0)
    assert all(sum(x//P == j for x in marks) == 1 for j in range(B))
    live = marks - closed
    raw = [0]*(P*B)
    for j, b in enumerate(OFFSET):
        raw[P*j+2] = b
    deleted = set().union(*(classify(g, live, raw)[1] for g in low))
    assert deleted == ({XI, PARTNER} if edge_case else set())
    old_live = sorted(live)
    live -= deleted
    holes = set(range(B)) - {s//P for s in live}
    keep = [j for j in range(0, B, 2) if not {j, j+1} & holes]
    u = len(keep)
    if edge_case:
        assert holes == {2, 4} and 2*u == B//2
    else:
        assert holes == {0} and 2*u > B//2
    if mode == "weak-hole" and 4*len(holes) <= B:
        assert 2*u > B//2, f"quarter boundary: holes={sorted(holes)}, u={u}, k={B//2}"
    survivors = {s//P: s for s in live if s//P//2*2 in keep}
    assert len(survivors) == 2*u
    # Verify before deletion and before fixing mates of broken blocks.
    if mode == "good":
        for values in cube(len(old_live)):
            z = raw.copy()
            for key, bit in zip(old_live, values):
                z[key] = bit
            assert evaluate(original, z)[0] == projected(z)
    rules = {s: (raw[s], 0, None) for s in range(B*P) if s not in live}
    for g in low:
        rule, extra = classify(g, live, raw)
        assert rule is not None and not extra
        rules[g[0]] = rule
    residual = [[substitute(g, rules) for g in layer] for layer in (mid, top)]
    parity = [sum(raw[j*P:(j+1)*P]) % 2 for j in range(B)]
    phase = sum(parity[j]*parity[j+1] for j in range(0, B, 2) if j not in keep) % 2
    assert phase == 1
    fresh = {s: (0, 0, None) for s in live}
    for i, (j, s) in enumerate(sorted(survivors.items())):
        fresh[s] = (parity[j], 1-2*parity[j], i)
    reduced = [[substitute(g, fresh) for g in layer] for layer in residual]
    name, bias, edges = reduced[-1][0]
    if phase and mode != "no-phase":
        reduced[-1] = [(name, -bias-int(mode != "tie"), [(s, -w) for s, w in edges])]
    skips = {s for s, w in reduced[-1][0][2] if isinstance(s, int)}
    if mode == "good":
        assert skips == {sorted(survivors.values()).index(ZETA)}
    identities = [(("id", s), -1, [(s, 1)]) for s in skips]
    relays = {s: (0, 1, ("id", s)) for s in skips}
    padded = [reduced[0]+identities, [substitute(reduced[-1][0], relays)]]
    gates = sum(map(len, padded))
    assert gates <= wires + 2*u <= wires + B
    if mode == "good":
        assert gates == 34
    ties = 0
    for bits in cube(2*u):
        z = raw.copy()
        for s in live:
            c, a, i = fresh[s]
            z[s] = c+a*bits[i] if a else c
        y, score = evaluate(original, z)
        ties += score == 0
        assert evaluate(residual, z) == (y, score)
        assert projected(z) == (ip(bits) ^ phase)
        answer = evaluate(reduced, list(bits))
        assert evaluate(padded, list(bits)) == answer
        assert answer[0] == ip(bits), (f"{mode}: bits={bits}, xi={z[XI]}, phase={phase}, "
            f"old_score={score}, new_score={answer[1]}, got={answer[0]}, IP={ip(bits)}")
    assert ties > 0
    print(f"W={wires} gates={sum(map(len,original))} old_cube={2**len(old_live)} "
          f"holes={sorted(holes)} u={u} phase={phase} reduced_cube={4**u} "
          f"old_ties={ties} skips={len(skips)} padded_gates={gates}")


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Run with assertions enabled.")
    choices = {"wrong-order", "wrong-source", "no-phase", "omit-skip", "tie", "weak-hole"}
    mode = sys.argv[1] if len(sys.argv) > 1 else "good"
    if len(sys.argv) > 2 or (len(sys.argv) == 2 and mode not in choices):
        sys.exit("Use one of " + ", ".join(sorted(choices)))
    if mode in {"good", "wrong-order", "wrong-source"}:
        projections(mode)
    if mode == "good":
        audit(mode, False)
        audit(mode, True)
    elif mode not in {"wrong-order", "wrong-source"}:
        audit(mode, mode == "weak-hole")
