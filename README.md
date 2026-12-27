# Conditional wire lower bounds for $S_5$ words, width-five paths and balanced formulas

[Preliminary report, version 0.2.1](report/report.pdf) · [LaTeX source](report/report.tex) · [Markdown proof](proofs/PROOF.md) · [Section 10](proofs/UNIFORM.md) · [Display crosswalk](proofs/CROSSWALK.md)

Archived on Zenodo as version 0.2.0: [doi:10.5281/zenodo.25697166](https://doi.org/10.5281/zenodo.25697166). Version 0.2.1 changes only the layout of the report (amsart, Latin Modern); its text, proofs and checks are those of version 0.2.0.


Assume Theorem 1.1 of Claude's [*Inner Product Is Hard for Depth-Two Threshold Circuits*](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000146-inner-product-depth-two-threshold/tex/intro.tex#L5-L19), note 000146, revision `a9d52cd52f439085d5bcb306a8c318cd258878e9`. The [quoted theorem](proofs/PROOF.md#eq-ip) bounds **gates** in terms of agreement on inner product. This report assumes it without reproving or auditing it. The deduction uses exact agreement only.

For each fixed local encoding and all sufficiently large legal bit lengths $N$, the conditional bounds below hold for every circuit that computes the specified output exactly on all legal inputs. Depth is an upper bound.

| Depth | Conditional lower bound |
|---|---|
| At most 2 | $2^{\Omega(N^{1/12})}$ gates and wires |
| 3 | $\Omega(N^{5/3}/\log^8 N)$ wires |
| 4 | $\Omega(N^{19/15}/\log^{16/5} N)$ wires |
| Every $d\ge3$ | $\Omega(N\max\{1,(N/\log^{12}N)^{\rho_d}\})$ wires |

Here $\rho_d=1/((6\cdot2^{d-2}-(-1/2)^{d-2})/5-1)$ and logarithms have base two. The [uniform proof](proofs/PROOF.md#eq-27) makes the implied constant and the length threshold independent of $d$ for each encoding.

## Problems and model

- Words over $S_5$ in a fixed injective constant-width code, with identity, equality to a prescribed or input target, or the full product as output.
- Directed reachability between prescribed endpoints through consecutive $5\times5$ Boolean matrices, or their full Boolean product.
- Evaluation of complete balanced binary formulas with independently encoded AND, OR and XOR labels and Boolean leaves. The proof uses a particular labeling for each block size.

Gates test nonnegative affine scores with arbitrary real coefficients. The circuits may be nonuniform, with arbitrary fan-in, shared outputs and skipped levels. Each incoming occurrence counts as one wire, including repetitions and raw inputs. The bounds above depth two concern wires. They give no average-case guarantee for these problems.

## Argument and limits

Each problem admits a [projection](proofs/PROOF.md#eq-5) to the inner product of two lists of block parities. As a restriction removes each circuit level, it preserves block positions even when some become empty. Enough intact pairs yield a smaller, exact inner product at depth two. The [assumed inequality](proofs/PROOF.md#eq-3) then rules out the proposed wire budget.

The gain $\rho_d=\Theta(2^{-d})$ does **not** meet the [Chen and Tell criterion](PRIORART.md#chen-tell). For one fixed problem, every $c>1$ must give infinitely many constant depths $d$ requiring more than $n^{1+c^{-d}}$ wires. The gain here falls below $c^{-d}$ eventually for every $1<c<2$. [Prior work](PRIORART.md) distinguishes the commutator reduction, the public projection discussion and the restriction and slicing theorems.

## Reproduction

Run the [finite checks](checks/README.md) from the repository root with a POSIX shell and Python 3.9 or newer.

~~~sh
./checks/run_all.sh
~~~

The runner uses only the Python standard library. It compares the positive results and fifteen specific rejections with [the expected transcript](checks/expected.txt). Set `PYTHON` to choose an interpreter. These examples cannot establish the asymptotic bounds.

Rebuild the PDF with pdfLaTeX and latexmk from a full TeX Live installation. The references are part of the source. The output is `report/build/report.pdf`.

~~~sh
cd report
latexmk -norc -pdf -interaction=nonstopmode -halt-on-error -file-line-error -no-shell-escape -outdir=build report.tex
~~~

## Status

One independent blind AI referee found that the deduction holds assuming Theorem 1.1 of note 000146. No human referee has reviewed the proof. Novelty is unknown. This release contains no machine-checked proof. The status of the distributional theorem added in version 0.2.0 is stated in [its own section](#distributional-theorem).

Section 12 of the report gives the AI-use statement.

## Citation and licenses

See [CITATION.cff](CITATION.cff), [Zenodo metadata](.zenodo.json) and [licensing](LICENSING.md). The text uses CC BY 4.0. The checks use Apache-2.0.

<a id="distributional-theorem"></a>

## A distributional bound for uniform $A_5$ words (version 0.2.0)

Version 0.2.0 adds one theorem, stated and proved separately in [Section 10](proofs/UNIFORM.md) of the report. The exact theorems above are unchanged. The new theorem concerns one input law and depth at most three.

Draw $g_1,\ldots,g_m$ independently and uniformly from $A_5$, each coded by its zero-based lexicographic tuple index in six bits, least significant first, and let $F(p)=[p(1)<p(2)]$ for the product $p=g_1\cdots g_m$ acting rightmost first. Assume the [probabilistic sign-rank theorem](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000146-inner-product-depth-two-threshold/tex/threshold.tex#L5-L10), Theorem 10.1 of note 000146 at the revision above, which is [quoted exactly](proofs/UNIFORM.md#eq-sr) with its constant $c$ and its requirement that $n$ be even. This is a different theorem of the note from Theorem 1.1. The report assumes it without reproving or auditing it. Then there are constants $c_0>0$ and $m_0$, depending only on $c$, such that for all $m\ge m_0$ and $0<\alpha\le1/2$, every threshold circuit of depth at most three that agrees with $F(g_1\cdots g_m)$ with probability at least $1/2+\alpha$ has

$$
W\ \ge\ c_0\max\left\lbrace m,\ \frac{m^2\alpha^{48}}{\log^8(2/\alpha)\log^{24}m}\right\rbrace
$$

wires. At $\alpha=m^{-1/144}$ this is $\Omega(m^{5/3}/\log^{32}m)$.

This is a statement about the uniform distribution on legal words and about depth at most three. It is not an exact bound, it gives no bound for other input distributions or at other depths, and it is not an average-case form of the bounds above. It entails no class separation. It does not meet the [Chen and Tell criterion](PRIORART.md#chen-tell).

For this theorem, one independent blind AI referee reviewed the argument on paper and found that the deduction holds given the imported theorem. No human referee has reviewed this proof. There is no machine-checked proof of this transfer. Novelty is unknown. See [prior work](PRIORART.md#distributional). The [display crosswalk](proofs/CROSSWALK.md#version-020-section-10) records the source of every display and each change. The finite checks [words.py and signrank.py](checks/README.md#uniform-a5-words) cover the sampling identity at small $m$ and finite instances of the estimates. They cannot establish the asymptotic statement.
