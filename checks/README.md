# Finite checks

Run from the repository root with a POSIX shell and Python 3.9 or newer.

~~~sh
./checks/run_all.sh
~~~

[The runner](run_all.sh) uses `PYTHON` if set and `python3` otherwise. It runs each program in a fresh isolated interpreter with bytecode output disabled, using only the standard library. No files are downloaded. The two positive runs must exit zero without diagnostics. Each negative run must exit one with a specific assertion. Both positive outputs and the ten final assertion messages must match [expected.txt](expected.txt) byte for byte after the runner labels the rejections. Any mismatch fails the run.

To examine an individual witness, run the program directly. The third command below deliberately fails.

~~~sh
python3 -I -B checks/replay.py
python3 -I -B checks/lemmas.py
python3 -I -B checks/replay.py tie
~~~

## Projections and a circuit with repeated wires

[replay.py](replay.py) checks the [word, path and tree projections](../proofs/PROOF.md#eq-5) on 804 inputs across the six dyadic choices with $m=2,4,8$. It uses one seven-bit injective code, all 120 prescribed targets and all 25 source and terminal pairs. The row action is checked at each prefix. At $AB$, the product takes 1 to 2 and the inverse row action takes 1 to 4. Looking at the final involution alone would miss a reversal. The 104,976 two-round slot selections use radix two only to test indexing.

The second example uses $m=128$, $P=16$, eight blocks, 163 gates and 5,416 incoming occurrences. The alternating sum of the positive count thresholds of a block is its parity. Let $x,y$ be the four-bit lists of alternating block parities. For each nonzero mask $a$, the middle layer tests $a\cdot y-5\,\mathrm{dist}(x,a)\ge t$ for $1\le t\le |a|$. Only $a=x$ can pass. Alternating the results over $t$ therefore gives $Q=F_{128,16}$, including zero when $x=0$.

By hand, the two occurrences of $\xi$ with weights $45,-30$ and the term $15(1-\xi)$ sum to 15. The top score becomes $30(Q-1)+5\zeta+3G$ for another raw bit $\zeta$ and an extra AND gate $G$. It accepts exactly when $Q=1$. The example tests the local elimination rule at $H=128$, $K=16$, outside the asymptotic contradiction.

- With the first marks, one hole leaves three intact pairs. Block offsets in order are `11101101`. The broken product is one. At fresh input zero, $\xi=1$, $\zeta=G=0$ and $Q=1$. The old score is zero, the complemented integer score is $-1$, and inner product is zero. Omitting the two occurrences changes the old score to $-15$.
- With the second marks, $G$ varies. Deleting its live inputs empties slots 2 and 4, numbered from zero. Exactly two pairs survive. This illustrates why [the strict bound](../proofs/PROOF.md#eq-7) needs fewer than a quarter holes.

The program checks 128 and 256 assignments before deletion and all 64 and 16 fresh assignments after substitution, respectively. One identity for a surviving skip gives 34 gates in each padded circuit.

## Restriction laws and exponents

[lemmas.py](lemmas.py) checks the [two-cutoff derivative](../proofs/PROOF.md#eq-12), [capped derivative](../proofs/PROOF.md#eq-30), column loads, conditional rank counts, interval pieces and changing edges. It uses rational arithmetic and integer square-root enclosures. The derivative grids test algebraic inequalities, independently of the examples for the allocation rule.

For the integrated example take $H=1$ and the tests $[3x_0-3x_1+2x_2-2x_3+x_4-x_5\ge0]$ and $[-x_0-x_1\ge-1]$. The first two positions close. Given shifts $z,t$, the reflected probabilities are $1/2+(z-t)/16$, $1/2+(z+t)/16$ and $1/2+z/16$ on the remaining four. The quadrature check integrates polynomials through degrees 6 in $z$ and 2 in $t$ by verifying each monomial moment. At mark rate $1/16$, enumeration and the difference of product endpoints both give $58326973/1073741824$. Allowing at most one mark with the same marginals gives $71201/1310720$. The eight optional fixings test [the multi-input charge](../proofs/PROOF.md#eq-31).

Both exponent recurrences and the $C=61$ rounding majorant are tested at 129 indices. The comparison runs from depth 3 through 100. In the transcript `comparison` denotes the reference exponent in [(22)](../proofs/PROOF.md#eq-22), `alternate_log` the loss from [(26)](../proofs/PROOF.md#eq-26), and `with_slicing` the [parity calculation](../PRIORART.md#slicing-comparison). Separate rounding tests use synthetic overheads and log coordinates for 338 cases with $D\ge1$ and 262 with $D<1$. They do not estimate the imported constant $c$.

## Negative controls

| Program | Argument | Error that must be detected |
|---|---|---|
| replay.py | `wrong-order` | Change $ABAB$ to $AABB$ at the all-one pair. |
| replay.py | `wrong-source` | Omit the initial path permutation. Source 2 fails at input 00. |
| replay.py | `no-phase` | Discard the broken product. |
| replay.py | `omit-skip` | Drop both repeated raw occurrences. |
| replay.py | `tie` | Negate a tied score without a downward shift. |
| replay.py | `weak-hole` | Assert a strict surplus of intact pairs at equality. |
| lemmas.py | `closed` | Count a closed interval using just one pair of cutoffs. Raising 1 to 2 passes neither 0 nor 1 anew. |
| lemmas.py | `one-mark` | Apply independent product endpoints to exclusive marks. |
| lemmas.py | `wrong-root` | Replace $-1/2$ by $+1/2$ in the power formula. |
| lemmas.py | `lose-log` | Replace 12 by 11 in the trial budget. A test gives $\log_2 n_r=508$ where the check requires 522. |

These checks test finite implications. They do not establish the uniform bounds, certify the imported theorem or sample the distribution of legal inputs. The mathematical argument is in the [proof](../proofs/PROOF.md).
