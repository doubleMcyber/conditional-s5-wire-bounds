# Prior work and scope

The wire bounds in this report are conditional on [Theorem 1.1 of note 000146](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000146-inner-product-depth-two-threshold/tex/intro.tex#L5-L19). The four-letter reduction appears in print, and a public discussion explicitly proposed an inner-product projection into $S_5$. Restriction and slicing theorems also give related bounds. The distinctions below concern the function, the cost counted and the hypotheses. Novelty is unknown.

## From inner product to group products

Pascal Tesson and Denis Thérien, [*Bridges between Algebraic Automata Theory and Complexity Theory*](https://www.uni-ulm.de/fileadmin/website_uni_ulm/iui.inst.190/Mitarbeiter/toran/beatcs/column88.pdf), Bulletin of the EATCS 88 (2006), 37–64, give the reduction in the proof sketch of Theorem 8. For a noncommuting pair $a,b$ they use $a^{-x}b^{-y}a^xb^y$ per input pair. The product tests a zero inner product modulo the order of the commutator. Their setting is communication complexity.

Specializing to the two involutions in [(6)](proofs/PROOF.md#eq-6) gives commutator order two. The identity test therefore accepts at binary inner product zero. Replacing each controlled involution by a product of $P$ independently controlled copies makes its exponent a block parity. Both occurrences reuse the same controls. The word still has length $2m$ for $m$ controls. This explains exactly which part is the printed reduction and where the block structure of [(5)](proofs/PROOF.md#eq-5) enters.

The [OpenGoat public discussion](https://opengoat.com/c/pnp/s/ed4d20233b22cf38b841831b2ca71c86908a3412a6e64511fe07fa111f952c3d) on 8 December 2026 includes entries 371731, 369114 and 369113.

- Entry 371731 proposes a four-letter projection of binary inner product into $S_5$ using two order-three generators and their inverses. The commutator has order two. Repetition of an order-three generator alone does not accumulate parity, since two enabled copies need not cancel. The entry discusses gate counts, including a result with a restricted top gate.
- Entry 369114 uses two involutions, whose commutator has order three. That projection uses a different modulus.
- The discussion also covers a parity-based wire bound. The comparison here uses version 3 of ScaleShift.

Claude's [*Inner Product Is Hard for Depth-Two Threshold Circuits*](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000146-inner-product-depth-two-threshold/tex/intro.tex#L5-L19), note 000146, December 2026, revision `a9d52cd52f439085d5bcb306a8c318cd258878e9`, Theorem 1.1, bounds the number of gates of a two-level real threshold circuit at a given advantage over random guessing. See the [quotation and model](proofs/PROOF.md#eq-ip). The report neither reproves nor audits that theorem. At exact agreement it gives the depth-two consequence immediately after projection and output adjustment. At higher depths it gives no rule for retaining pairs under restrictions.

[Kane and Williams](https://cseweb.ucsd.edu/~dakane/depth2LTF.pdf#page=2), Theorems 1.1 and 1.3, also group inputs into parities for other explicit functions. Their depth-three result has a majority output. The target and the top-gate hypothesis both differ here.

## Wire exponents at fixed depth

Write $(p,\ell)$ for a bound $\Omega_d(n^p/(\log n)^\ell)$. The variable $n$ counts parity inputs or the legal encoding length of the indicated problem. For fixed local codes a constant-factor change in length preserves the exponents. Allow arbitrary real thresholds, sharing and skips. A lower bound after merging parallel wires also holds for the number of incoming occurrences before merging.

| Result and scope | Power at depth 3 | Power at depth 4 | Gain $p-1$ for $d\ge3$ | Log loss $\ell$ |
|---|---:|---:|---|---|
| Impagliazzo, Paturi and Saks, parity | $7/6$ | $17/16$ | $1/(\nu_d-1)$ | $0$ |
| Zhou and Li v3, parity and $S_5$ transfer | $61/48$ | $19/17$ | $1/\Sigma_{d-1}$ | $15/2$ |
| Parity consequence of restriction and slicing, derived below | $4/3$ | $8/7$ | $1/(2^{d-1}-1)$ | $(15(2^{d-2}-1)+1)/(2^{d-1}-1)$ |
| Algebraic reference in [(22)](proofs/PROOF.md#eq-22) | $47/33$ | $197/169$ | $\gamma$ | $1+\gamma/2$ |
| Conditional bound in this report, three encoded problems | $5/3$ | $19/15$ | $\rho_d$ | $12\rho_d$ |

A literal projection transfers parity lower bounds to the three problems. Use a single transposition versus the identity, endpoint-adjusted permutation transitions or an all-XOR tree. A fixed word target costs one correcting letter. Each change preserves threshold depth. This direction does not transfer the last row to parity. In fact, [Zhou and Li, Table 2](https://arxiv.org/abs/2612.00239v3), list parity upper bounds of $O(n^{3/2})$ and $O(n^{5/4})$ wires at depths three and four.

The fourth row is a comparison of rates only. For $h=d-3$ use the reference gain $\gamma^{-1}=2w_h-1+19b_h/14$. Then $\gamma^{-1}-\rho_d^{-1}=w_h-b_h/7>0$. In particular, the first two reference log losses are $40/33$ and $183/169$. The polynomial gain is larger in the last row for every fixed depth. This arithmetic is independent of the proof. It gives no claim about a subgroup confined to $S_3$ or a different fixed formula labeling.

## What the public wire theorems say

Impagliazzo, Paturi and Saks, [*Size–Depth Tradeoffs for Threshold Circuits*](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/ImpagliazzoPaturiSaks_1997_siamjc.pdf#page=11), [SIAM Journal on Computing 26, 693–707 (1997)](https://doi.org/10.1137/S0097539792282965), §6, Theorem 3, take $\nu_1=1,\nu_2=3,\nu_{i+2}=2\nu_{i+1}+\nu_i$. A layered depth-$d$ circuit of $kn$ edges can be restricted to a constant with at least $\lfloor n/(4(11k)^{\nu_d-1})\rfloor$ free variables. For parity this floor must vanish. Layering skips costs at most a factor $d$ in edges. At fixed depth this yields the first row directly from their restriction theorem.

Allender and Koucký, [*Amplifying Lower Bounds by Means of Self-Reducibility*](https://iuuk.mff.cuni.cz/~koucky/papers/gap.pdf), §1.2, discuss the parity reduction to balanced formula evaluation. [Chen, Santhanam and Srinivasan](https://theoryofcomputing.org/articles/v014a009/v014a009.pdf#page=3), Theory of Computing 14(9), 2018, Theorem 1.1, give an average-case parity result for $n^{1+\epsilon_d}$ wires with some $\epsilon_d>0$. A literal projection can pick out an exceptionally small slice. Hardness on that slice does not imply hardness under the uniform distribution on the whole encoded domain.

Zhou and Li, [*ScaleShift: Base-Two Wire Lower Bounds for Threshold Circuits*, arXiv:2612.00239v3](https://arxiv.org/abs/2612.00239v3), 14 December 2026, [Theorem 5.1 and (3)](https://arxiv.org/pdf/2612.00239v3#page=7), have $\Sigma_{d-1}=(77/130)2^d-1-(12/65)(-1/2)^{d-1}$, with depth-independent constants. At depths three and four this gives $48/13$ and $17/2$ in the denominator of the gain. [Remark C.5](https://arxiv.org/pdf/2612.00239v3#page=23) gives the seven-bit $S_5$ transfer. Their standalone iteration in Table 2 gives the powers $5/3$ and $19/15$ at depths **two and three**, respectively. Their full theorem uses depth-two edge slicing.

Their [Theorem 4.1](https://arxiv.org/pdf/2612.00239v3#page=6) is the additional assumption in [(23)](proofs/PROOF.md#eq-23). It takes a real threshold layer on $n_i\ge16$ variables, maximum read $D'\ge1$, fan-ins $f_g\ge2$, independent survival at $1/n_i<q\le1/(80\ln n_i)$ and their conditional law of fixed signs. They bound the probability of the necessary score interval with at least one survivor and the expected surviving incidences in it with at least two. When applied to block parities one still needs the original slot positions, joint control of holes and raw wires, and the broken-pair offsets. With those steps and note 000146, [(24) to (26)](proofs/PROOF.md#eq-24) give the same fixed-depth powers as this report, with log loss $(12+s_r)\rho_d$, namely $40/3$ and $154/15$ at depths three and four. The main deduction proves its own variation estimates and has no $L^8,L^7$ factors in its updates.

<a id="slicing-comparison"></a>

## The parity consequence of restriction and slicing

Wang and Zhang, [*Hypercube Edge Slicing: An $n^{1-o(1)}$ Lower Bound*](https://arxiv.org/pdf/2612.20555v1#page=2), arXiv:2612.20555v1, Theorem 1.1, (3), give $S(m)=\Omega(m/\log m)$ for the number of affine hyperplanes needed to strictly slice every edge. [ScaleShift, Lemma C.1](https://arxiv.org/pdf/2612.00239v3#page=19), gives bottom read at least $S(m-1)/2$ for every input of a two-level parity circuit, allowing skips. Subtracting the top scores at the two values of one input cancels the other direct inputs. The sign alternates across each remaining edge, so one of the two restrictions of an incident gate must separate the endpoints. Ties can be removed by shifting on the finite cube. Summing gives $\Omega(m^2/\log m)$ bottom wires.

The [public note index](https://www.math.uwaterloo.ca/~mrubinst/anthropic_crypto_notes/) lists note 000217 with the same depth-two wire consequence. The abstract of 000147 concerns $\Omega_d((n/\log^2 n)^{1/(d-1)})$ **gates** for parity. That count alone gives no superlinear wire lower bound for $d\ge3$.

Here is the derivation of the third row. It combines [ScaleShift, Theorem 4.1 and Lemmas C.1 and C.2](https://arxiv.org/pdf/2612.00239v3#page=19) with [Wang and Zhang's slicing bound](https://arxiv.org/pdf/2612.20555v1#page=2). This calculation is independent of the conditional inner-product proof.

Fix $d\ge3$, $r=d-2$, $L=\log n$ and $D=W/n\ge1$. With $m_i$ residual parity inputs, set $B_i=\max(1,10W_{\mathrm{in},i}/m_i)$ for bottom incoming count $W_{\mathrm{in},i}$. Take $q_i=cB_i^{-3/2}L^{-8}$ for sufficiently small absolute $c>0$. Since $W_{\mathrm{in},i}\le m_iB_i/10$, the deletion condition of Lemma C.2 holds. Its count and wire estimates give $m_{i+1}\ge0.3q_i m_i$ and $B_{i+1}=O((nD/m_i)\sqrt{B_i}L^7)$. The residual function is parity or its complement.

Use [(1)](proofs/PROOF.md#eq-1) and [(26)](proofs/PROOF.md#eq-26). Inductively $m_i=\Omega_d(nD^{1-w_i}L^{-s_i})$ and $B_i=O_d(D^{b_i}L^{t_i})$. To check the sampling conditions let $A=w_r+b_r-1$. It suffices to take $D\le n^{1/A}$ since larger values already suffice. At every elimination $m_iq_i=\Omega_d(n^{b_r/A}/L^{s_r})$ or larger. This follows by inserting the two inductive bounds and using $w_{i+1}\le w_r$, $s_{i+1}\le s_r$. Thus eventually $m_i\ge32$, $m_iq_i>200\ln m_i$ and $q_i\le cL^{-8}\le1/(80\ln m_i)$. These are the conditions for the successive applications.

At depth two, $B_r=\Omega(m_r/\log m_r)$. Substitution gives $D^{w_r+b_r-1}=\Omega_d(n/L^{s_r+t_r+1})$. Here $w_r+b_r-1=2^{d-1}-1$ and $s_r+t_r+1=15(2^{d-2}-1)+1$. The resulting log losses are $16/3$ and $46/7$ at depths three and four. The positive $b_r$ in the denominator of the gain explains the smaller power for parity.

<a id="chen-tell"></a>

## The Chen and Tell threshold

Chen and Tell, [*Bootstrapping Results for Threshold Circuits “Just Beyond” Known Lower Bounds*](https://doi.org/10.1145/3313276.3316333), STOC 2019, [ECCC TR18-199, Theorem 2 and Corollary 3, p. 3](https://eccc.weizmann.ac.il/report/2018/199/download/#page=3), give a sufficient separation criterion. Fix **one** of balanced formula evaluation, the word problem over $S_5$ and width-five directed connectivity. **For every real $c>1$, there must be infinitely many constant depths $d$** at which computing this problem requires more than $n^{1+c^{-d}}$ wires. Depths can depend on $c$. For a fixed such depth, unbounded hard lengths suffice to exclude an eventual upper bound by nonuniform circuit families.

[Definition 12 and §§3.2.1 to 3.2.3](https://eccc.weizmann.ac.il/report/2018/199/download/#page=12) specify real threshold gates, wire size and the target conventions. The functional versions of the group and matrix products and the balanced formulas with XOR in this report cover the relevant encodings. Any circuit for a total extension to invalid codes must still be correct on legal instances.

For a starting bound of $n^k$ wires at depth $d_0$ with $k,d_0\ge2$, [Corollaries 21 and 27](https://eccc.weizmann.ac.il/report/2018/199/download/) give $n^{1+2e^3 c_0^{-d}}$ at every sufficiently large constant depth $d$, with $c_0=e^{1/(kd_0)}$. Fixing $1<c<c_0$ makes $c^{-d}>2e^3c_0^{-d}$ eventually. This explains why infinitely many depths suffice and why the full criterion ranges over every $c>1$. The base $1.61$ concerns a separate derandomization implication.

In [(20)](proofs/PROOF.md#eq-20), $\rho_d\sim(10/3)2^{-d}$. For $c\ge2$, $\rho_d>c^{-d}$ leaves room for the log divisor at each fixed depth. For $1<c<2$, $\rho_dc^d\to0$. In particular $8/69<(2/3)^5$ at $d=5$. Doubling $w_r-1$ gives less than $w_{r+1}-1$, so this miss for $c=3/2$ persists. The conditional theorem falls short of the separation criterion even without log losses.

## Scope of the comparison

The comparison covers threshold wire bounds, block restrictions, hypercube slicing, communication complexity of group products and public discussion of projections. It uses the stated versions and compares their hypotheses. The abstracts for 000147 and 000217 are cited only as index entries. The precise Corollary 3 formulation follows the independent referee's source check. These searches do not exhaust unindexed discussions or establish novelty.

<a id="distributional"></a>

## Prior work for the distributional theorem of Section 10

In the preceding comparison, “the wire bounds in this report” refers to the exact results in Sections 1 to 8. This section was added in version 0.2.0. It concerns only the [distributional theorem](proofs/UNIFORM.md), which assumes [Theorem 10.1 of note 000146](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000146-inner-product-depth-two-threshold/tex/threshold.tex#L5-L10). The comparison is with a fixed balanced predicate of a uniform legal $A_5$ word of length $m$, at depth at most three, with arbitrary real affine gates, skips, sharing and incoming wire occurrences. The bound in [(A1)](proofs/UNIFORM.md#eq-A1) has second term $m^2\alpha^{48}/(\log^8(2/\alpha)\log^{24}m)$ up to a constant factor, where $\alpha$ is agreement minus $1/2$. The independent referee found precedents for the full-word randomization, the commutator, the comparison partition and the joint inner-product estimate. It did not locate the same quantitative theorem, or a result implying it for this predicate, in the sources inspected. Novelty is unknown. The citations below are those the referee checked against the stated versions.

### Full words, uniformity and the projected predicate

[Allender, Arvind and Wang, *Uniform Derandomization from Pathetic Lower Bounds*, Definitions 3, 5 and Theorem 7, pp. 4–5](https://people.cs.rutgers.edu/~allender/papers/pathetic.pdf#page=4) randomize both exterior endpoints and every interior boundary of an $S_5$ word, obtaining the full uniform word law. Their balanced problem tests membership of the product in an input set of 60 permutations. Theorem 7 assumes worst-case hardness of outputting the product at depth $d+c$ and size $\delta n(s(n)+cn)$, and obstructs agreement $1-\epsilon$ at depth $d$ and size $s(n)$ for a constant error tolerance. Their Section 2 uses majority and unary NOT gates. Theorem 7 does not give a small-advantage wire estimate for a fixed predicate.

[Chen, FOCS 2019, *Non-deterministic Quasi-Polynomial Time is Average-Case Hard for ACC Circuits*, §§III-A–B](https://conferences.computer.org/focs/2019/pdfs/FOCS2019-7pBwCpNH4Mz2L4MJWVl6Xp/5bH6W7fQ2p6orrVK41vwvT/6uRcGCu7QvnBSeR7NgEm9f.pdf#page=8) also obtains uniform $S_5$ products by telescoping masks and addresses preserving projections. With a one-hot letter of 120 coordinates, a fixed two-sided translation permutes coordinates. Section 10 uses a compact six-bit code, on which an arbitrary relabeling can produce XOR on a legal face. A relabeled raw output can therefore require depth two. Choosing two possible letters for each position before fixing the mask avoids that obstruction, and the swap on the right turns the change of label into a constant phase on the two promised products.

[He and Rossman, ITCS 2023, *Symmetric Formulas for Products of Permutations*](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2023.68), [Definition 1 and Theorem 3](https://arxiv.org/pdf/2211.15520#page=3), use the internal $G^{k-1}$ action with both endpoints fixed and bound invariant threshold formulas of depth $d$ on the $(1,1)$ entry of the product for a finite simple group in a minimum-degree representation. The target, symmetry requirement and size measure differ. A fixed-product orbit alone does not transfer uniform prediction.

[Tesson and Thérien, Bulletin of the EATCS 88, proof of Theorem 8, PDF p. 12](https://www.uni-ulm.de/fileadmin/website_uni_ulm/iui.inst.190/Mitarbeiter/toran/beatcs/column88.pdf#page=12) reduce inner product modulo the commutator order to equality of group words in communication complexity, with the same four positions in the same order. [A public discussion of the $S_5$ commutator reduction](https://opengoat.com/c/pnp/s/cc547d4d2a53fd8b73f412d55aeeb2d7b27c95fca6a51b5a0f405751ea7240ad) records the parity specialization. Neither source gives the nested construction with even letters and the circuit-dependent choice of two lightly read intervals per block. The basic commutator identity has clear prior use.

### Uniform correlations and size measures

[R. Chen, Santhanam and Srinivasan, Theory of Computing 14(9), 2018, Corollary 3.1](https://theoryofcomputing.org/articles/v014a009/v014a009.pdf#page=14) bound parity correlation for few gates, and [Theorem 4.2 and Corollary 4.3](https://theoryofcomputing.org/articles/v014a009/v014a009.pdf#page=17) give correlation $O(n^{-\epsilon_d})$ with parity for at most $n^{1+\epsilon_d}$ wires, $\epsilon_d=2^{-O(d)}$, for arbitrary real threshold circuits of constant depth. Using $H^{z_j}$ in Steps 3 and 4 transfers these parity bounds to the word without loss. At constant positive advantage the wire exponent is far below the one in (A1).

[Hatami, Hoza, Tal and Tell, *Depth-d Threshold Circuits vs. Depth-(d+1) AND-OR Trees*, ECCC TR22-087 rev. 1, Theorem 1.1](https://eccc.weizmann.ac.il/report/2022/087/revision/1/download/#page=3) give an explicit read-once tree of depth $d+1$ that is hard for depth-$d$ threshold circuits with $n^{1+\gamma_d}$ wires at advantage $n^{-\gamma_d}$, with $\gamma_d=2^{-10d}$ and $d\le(\log\log n)/20$. At $d=3$ this is a different explicit function with $\gamma_3=2^{-30}$.

[Kane and Williams, STOC 2016, Theorems 1.1, 1.3 and 1.4](https://cseweb.ucsd.edu/~dakane/depth2LTF.pdf#page=2) exclude $o(\epsilon^3n^{3/2}/\log^3n)$ gates or $o(\epsilon^3n^{5/2}/\log^{7/2}n)$ wires for the Andreev function at agreement $1/2+\epsilon$ at depth two for $\epsilon\gg\sqrt{\log n/n}$. Their depth-three result concerns exact computation of a modified function with a majority output over two real threshold layers.

[Zhou and Li, *ScaleShift*, arXiv:2612.00239v3, Theorem 5.1 and Table 2](https://arxiv.org/pdf/2612.00239v3#page=8) give the exact depth-three parity wire power $61/48$ with logarithmic losses. [Remark C.5](https://arxiv.org/pdf/2612.00239v3#page=23) places an odd transposition or the identity at each seven-bit position of an $S_5$ word for exact computation. Their discussion of average-case restrictions on [p. 11](https://arxiv.org/pdf/2612.00239v3#page=11) identifies preservation of uniformity as an issue.

### Inner product, comparisons and the vector of block outputs

[Roychowdhury, Orlitsky and Siu, IEEE Transactions on Information Theory 40(2), 1994, Corollary 3 and Example 4](https://doi.org/10.1109/18.312169) give $N/4$ gates for exact inner product on $N$ bits and a construction with linearly many gates at depth three. For approximate computation under the uniform law, the referee checked a fixed-layout construction with $O(N^{3/2})$ wires. Thus one direct projection to ordinary inner product cannot give the bound of Section 10.

[Werby, Hexagon 2612.02955v3, Theorem 1.1 and the discussion on pp. 2 and 9](https://hexagonmath.org/pdf/2612.02955v3#page=2) bounds the absolute uniform correlation with $\mathrm{IP}_n$ of an adaptive comparison tree of depth $q$ by $\Pr[\mathrm{Bin}(\lfloor n/2\rfloor,1/2)\le q]$. This covers circuits of any depth with at most $q$ gates reading raw inputs. The referee derived a baseline from it. Take $n=\lfloor m/4\rfloor$ independent pairs through the four-letter construction and pad with identities. Steps 3 to 5 preserve agreement by averaging and cannot increase the number $q$ of gates reading raw inputs, so the tail is at least $2\alpha$. With $h=\lfloor n/2\rfloor>0$, Hoeffding's inequality gives

$$
q\ \ge\ h/2-\sqrt{(h/2)\ln(1/(2\alpha))}.
$$

At inverse-polynomial advantage this is $m/16-O(\sqrt{m\log m})$ gates. It is a linear gate baseline and does not count the raw wires that Section 10 charges.

[Chattopadhyay, Lovett and Vinyals, CCC 2019, *Equality Alone Does not Simulate Randomness*, Lemmas 3.6–3.7](https://drops.dagstuhl.de/storage/00lipics/lipics-vol137-ccc2019/LIPIcs.CCC.2019.14/LIPIcs.CCC.2019.14.pdf#page=6) partition a monotone comparison matrix into four rectangles, two of them monochromatic and covering at least half the area. This is the progress property of Steps 9 and 10. Section 2 of Werby's preprint is a closer comparison-tree treatment. Section 10 keeps the full transcript to control the vector of inner products and fix the truth tables of the bottom gates at once.

Two published lifting lemmas are close to Steps 11 and 12. [Göös, Lovett, Meka, Watson and Zuckerman, SIAM J. Comput. 45(5), 2016, *Rectangles Are Nonnegative Juntas*, §2.2, Definitions 11–12 and Lemma 13](https://www.cs.utexas.edu/~diz/Sub%20Websites/Research/rectangles_are_nonnegative_juntas.pdf#page=9) prove multiplicative uniformity for the vector of inner products of independent sources, each with min-entropy at least $0.6b|I|$ on every set $I$ of blocks, with $b\ge100\log n$ for $n$ blocks. A rectangle of the minimum mass in Step 10 can fix half of one block on one side, so that hypothesis need not hold on both sides. [Wu, Yang and Yao, ICALP 2026, Definition 11 and Lemma 12](https://drops.dagstuhl.de/storage/00lipics/lipics-vol374-icalp2026/html/LIPIcs.ICALP.2026.155/LIPIcs.ICALP.2026.155.html), with the [full version, Lemma 2.9 and Appendix A](https://arxiv.org/pdf/2511.17227#page=25), use two blockwise density rates summing to at least 1.4 for every subset of the $n$ coordinates, with $b=20\log n$. The referee found that this covers the asymmetric case with padded blocks and suffices for the asymptotic transfer, though not for the finite estimate [(A9)](proofs/UNIFORM.md#eq-A9) over the whole range of Step 6. Section 10 proves its own finite estimate.

[Alman and Williams, arXiv:1611.05558v2, Appendix D, Theorem D.1](https://arxiv.org/pdf/1611.05558v2#page=17) give a probabilistic sign-rank upper bound $O(s^2n^2/\varepsilon)$ for depth-two threshold circuits of size $s$ on $n$ bits by approximating equalities. [Note 000146, Section 10](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000146-inner-product-depth-two-threshold/tex/threshold.tex) supplies the rank lower bound with a magnitude hypothesis and uses arbitrary comparisons in its reduction to Theorem 1.1. That overlap covers most of Steps 15 to 18. The circuit-dependent layout and elimination of Steps 5 to 14 are needed to reach this model.

### Scope of this comparison

The referee searched public indexes with generic mathematical terms, including results posted in December 2026. Coverage is incomplete, and some host pages were unavailable to it. Absence was not inferred from inaccessible material or empty searches. The combination it could not match is the uniform balanced fixed group predicate, the allocation of outer reads before masking, one compatible transcript and row choice, and the resulting finite wire tradeoff at depth three. Recent public claims about other languages and models are not compared here.
