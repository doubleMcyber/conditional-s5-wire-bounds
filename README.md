# Conditional wire lower bounds for $S_5$ words, width-five paths and balanced formulas

[Preliminary report, version 0.1.0](report/report.pdf) · [LaTeX source](report/report.tex) · [Markdown proof](proofs/PROOF.md) · [Display crosswalk](proofs/CROSSWALK.md)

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

The runner uses only the Python standard library. It compares the positive results and ten specific rejections with [the expected transcript](checks/expected.txt). Set `PYTHON` to choose an interpreter. These examples cannot establish the asymptotic bounds.

Rebuild the PDF with pdfLaTeX and latexmk from a full TeX Live installation. The references are part of the source. The output is `report/build/report.pdf`.

~~~sh
cd report
latexmk -norc -pdf -interaction=nonstopmode -halt-on-error -file-line-error -no-shell-escape -outdir=build report.tex
~~~

## Status

One independent blind AI referee found that the deduction holds assuming Theorem 1.1 of note 000146. No human referee has reviewed the proof. Novelty is unknown. This release contains no machine-checked proof.

Section 11 of the report gives the AI-use statement.

## Citation and licenses

See [CITATION.cff](CITATION.cff), [Zenodo metadata](.zenodo.json) and [licensing](LICENSING.md). The text uses CC BY 4.0. The checks use Apache-2.0.
