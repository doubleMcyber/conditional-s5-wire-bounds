# Conditional wire lower bounds for $S_5$ words, width-five paths and balanced formulas

Preliminary technical report, version 0.2.0. [PDF](../report/report.pdf) · [Source](../report/report.tex) · [Display crosswalk](CROSSWALK.md) · [Prior work](../PRIORART.md) · [Section 10](UNIFORM.md)

Assuming Theorem 1.1 of note 000146, we derive wire lower bounds for exact threshold circuits on three problems. At depth three the bound is $\Omega(N^{5/3}/\log^8 N)$ for $N$ input bits. A projection places the inner product of two lists of block parities inside each problem. We restrict the circuit one level at a time while keeping enough pairs of blocks intact. At depth two each intact pair supplies two independent bits to an inner product. The assumed gate bound then rules out the original wire budget.

## 1. Model and conditional result

A circuit is a nonuniform directed acyclic graph. On Boolean signals $z_j$ each gate outputs one exactly when $b+\sum_j a_jz_j\ge0$, with arbitrary real coefficients. Ties accept. Fan-in, sharing and skips are unrestricted. Depth counts gates on a longest path. The wire count $W$ counts every incoming occurrence, including raw inputs, repeated uses and wires to outputs. A bias costs no wire.

**Conditional theorem.** Assume Claude's *Inner Product Is Hard for Depth-Two Threshold Circuits*, note 000146, Theorem 1.1 [IP](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000146-inner-product-depth-two-threshold/tex/intro.tex#L5-L19). Fix any local encoding in §2. On every sufficiently large legal bit length $N$, every circuit exact on all legal inputs satisfies the following bounds. Each row gives a depth cap.

<a id="eq-results"></a>

| Depth | Conditional lower bound |
|---|---|
| At most 2 | $2^{\Omega(N^{1/12})}$ gates and wires |
| 3 | $\Omega(N^{5/3}/\log^8 N)$ wires |
| 4 | $\Omega(N^{19/15}/\log^{16/5} N)$ wires |
| Every $d\ge3$ | $\Omega(N\max\{1,(N/\log^{12}N)^{\rho_d}\})$ wires |

Here $\rho_d=1/((6\cdot2^{d-2}-(-1/2)^{d-2})/5-1)$. For a fixed encoding the constant and the length threshold in the last row are independent of $d$. Logs have base two unless written $\ln$.

The inputs are words over $S_5$, sequences of width-five Boolean transitions, or complete balanced formulas with independent labels and leaves. Section 2 specifies the output conventions. The theorem gives no average-case guarantee on these inputs and no gate bound of the displayed order above depth two.

The gain $\rho_d=\Theta(2^{-d})$ misses the Chen and Tell bootstrapping threshold [CT](https://eccc.weizmann.ac.il/report/2018/199/download/#page=3). Section 9 explains the quantifiers.

### 1.1. Exponents at fixed depth

For $d\ge3$ let $r=d-2$ count the levels to remove. Write $\rho=\rho_d$ and define

<a id="eq-1"></a>

$$
 w_0=b_0=1,\qquad w_{i+1}=w_i+\tfrac32 b_i,\qquad
 b_{i+1}=w_i+\tfrac12 b_i,\qquad \rho=(w_r-1)^{-1}.                 \tag{1}
$$

For fixed $d$, the conditional wire bound we first prove is

<a id="eq-2"></a>

$$
 W=\Omega_d\!\left(N^{1+\rho}/(\log N)^{12\rho}\right).          \tag{2}
$$

Sections 2 to 6 establish this form. Section 7 measures the effect of a different restriction estimate. Section 8 proves the uniform statement under the same sole premise as [(2)](#eq-2). It uses the elementary inequality [(25)](#eq-25) from §7.

### 1.2. The imported theorem

In the note, $\mathsf{THR}\circ\mathsf{THR}$ has bottom gates on raw bits and one output gate reading bottom gates and possibly raw bits. Both levels use real thresholds with equality accepted. Size $s$ counts gates including the output. For $x,y\in\{0,1\}^n$ put $\mathrm{IP}_n(x,y)=\bigoplus_{j=1}^n x_jy_j$. The following is Theorem 1.1 of note 000146, p. 2 [IP](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000146-inner-product-depth-two-threshold/tex/intro.tex#L5-L19).

<a id="eq-ip"></a>

> There is a constant $c>0$ such that the following holds for all $n\ge1$ and $\alpha>0$. If a $\mathsf{THR}\circ\mathsf{THR}$ circuit of size $s$ agrees with $\mathrm{IP}_n$ on at least a $\frac12+\alpha$ fraction of the inputs, then
>
> $$
> \alpha^{-6}\,\log(2/\alpha)\,\log^2(2sn)\,\log(2sn/\alpha)\;\ge\; c\,n^{1/4}.
> $$
>
> In particular, $s\ge2^{\Omega(n^{1/12})}$ for every constant $\alpha$.

The constant $c$ is unspecified. We assume this statement without reproving or auditing it. There is no restriction to even lengths, small weights or a prescribed margin. Section 6 of the note cautions that its circuit argument is uninformative for $n<2^{2000}$.

Write $u$ for the number of pairs. Agreement is measured over all $2^{2u}$ inputs, so the premise in this notation gives

<a id="eq-3"></a>

$$
 \alpha^{-6}\log(2/\alpha)\,\log^2(2su)\,\log(2su/\alpha)
 \ \ge\ c u^{1/4}.                                               \tag{3}
$$

We use only exact computation, $\alpha=1/2$. Let $m\ge2$, $L=\log m$, $1\le u\le m$ and $s\le m^3$. The last two logarithms before taking powers are at most $5L$ and $6L$. Thus $cu^{1/4}\le128(5L)^2(6L)=19200L^3$, or

<a id="eq-4"></a>

$$
 u\le J L^{12},\qquad J=\max\{1,(19200/c)^4\}.                   \tag{4}
$$

The exponent $12$ comes from the cube of a logarithm and the fourth root of the number of pairs.

Without a polynomial gate budget, [(3)](#eq-3) at exact agreement gives $\log s\ge c' u^{1/12}-O(\log u)$ for some $c'>0$ by taking a cube root. This is the form used for depth at most two. Neither the integer representation inside the note's proof nor the even-length condition of its separate rigidity theorem is a hypothesis here. The advantage $\alpha$ refers to correctness on the entire input cube, independently of what fraction of blocks survives a restriction.

## 2. A common projection

For words, use a fixed injective code of constant width per letter of $S_5$ (seven bits suffice). For paths, use a $5\times5$ Boolean matrix for each transition between consecutive layers. For formulas, use a complete binary tree with all leaves at the same depth, independent constant-width labels for AND, OR and XOR, and separately encodable Boolean leaves.

Call an integer dyadic if it is $2^j$ for some integer $j\ge0$. Choose a dyadic $m$ before choosing any restriction parameters. For $n$ letters or transitions reserve $e=1$ or $2$ positions, respectively. Take the largest dyadic $m\le(n-e)/2$, so $(n-e)/4<m\le(n-e)/2$. For a tree take $m$ equal to its leaf count. In every case $\beta N\le m\le N$ for some fixed $0<\beta\le1$ at every sufficiently large legal length. A fixed number of additional constant-width fields, such as an input target, preserves this fit.

For any dyadic $P\le m/2$ divide $m$ independent controls into $k=m/(2P)$ consecutive pairs of blocks, each block of length $P$. Denote the two parities of pair $j$ by $a_j,b_j$ locally. Our common function is

<a id="eq-5"></a>

$$
 F_{m,P}=\bigoplus_{j=1}^k(a_j\land b_j).                         \tag{5}
$$

**Words.** Compose right to left. Take $A=(13)$ and $B=(12)(34)$. Then $AB=(1234)$, so $C=(AB)^2=(13)(24)$ is a nonidentity involution. For $G=A$ or $B$, the letters $G^{z_1}\cdots G^{z_P}$ multiply to $G$ raised to the parity of the block. Use the same controls in both copies of each block. Tesson and Thérien [TT](https://www.uni-ulm.de/fileadmin/website_uni_ulm/iui.inst.190/Mitarbeiter/toran/beatcs/column88.pdf) give this four-letter commutator reduction. Here both generators are involutions, so

<a id="eq-6"></a>

$$
 A^a B^b A^a B^b =
 \begin{cases}
  1 & (a,b)=(0,0),(1,0),(0,1),\\
  C & (a,b)=(1,1).
 \end{cases}                                                     \tag{6}
$$

The $4kP=2m$ letters multiply to $C^{F_{m,P}}$. Testing identity gives the complement of [(5)](#eq-5). For prescribed target $\tau$, append $\tau$ on the right and test equality to $\tau$. Fix an input target to the identity. For the full product choose an output bit distinguishing $1$ and $C$. Pad with identities. The active letters generate a dihedral group of order eight since $A$ inverts $AB$ by conjugation and lies outside its four powers. This construction does not fit inside $S_3$.

**Paths.** The row at $v$ for letter $g$ goes to $g^{-1}(v)$. Two letters $g,h$ act as $h^{-1}g^{-1}=(gh)^{-1}$. The prefix $AB$ therefore sends row 1 to 4. Pad with identity transitions. Use fixed endpoint permutations sending the prescribed source to 1 and 1 to the prescribed terminal. The middle sends 1 to 1 or 3, which the last permutation distinguishes. This gives the complement of [(5)](#eq-5) as reachability or as one entry of the full Boolean product. The construction also fits a width-at-most-five domain containing these instances. Vertex 5 alone would miss the change.

**Formulas.** Use XOR within each block, AND between mates and balanced XOR above the $k$ products. The height is $\log P+1+\log k=\log m$, including empty runs of levels at $P=1$ or $k=1$. These labels belong to the instance. The deduction covers this chosen labeling and the problem with variable labels. The chosen labeling may depend on the block length. There is no assertion for arbitrary prescribed labels.

## 3. What must survive

Each physical input bit in §2 is constant or a literal of one control. Absorb constants and negative literal offsets into biases and merge equal inputs at each receiver. Reusing a control may increase its fan-out, but each original occurrence supplies at most one new term. Neither depth nor wire count increases. Each control is essential for every $P$. Set just one bit in its mate block to one, and all bits other than this mate and the tested bit to zero. Consequently $W\ge m$. A bare input cannot be the chosen output.

### 3.1. Keeping block positions

Suppose $P=\prod_{i<r}K_i$ with each $K_i$ a power of two. Start with one slot per control. At step $i$, group consecutive sets of $K_i$ slots inside each original block. Keep at most one free control per group and fix the rest. Even an empty group becomes a slot, called a hole. Never compact the list. By induction, a slot after $i$ steps represents a particular consecutive interval of $P_i=\prod_{j<i}K_j$ original controls, whether empty or occupied.

At the end there are $n_r=m/P=2k$ slots, one per original block. A nonhole contributes a distinct free bit XOR a fixed parity. Each hole can spoil at most one pair. If there are $h_r<n_r/4$ holes, the number $u$ of intact pairs satisfies

<a id="eq-7"></a>

$$
 u\ge k-h_r> k/2=n_r/4.                                        \tag{7}
$$

Strictness matters. In four pairs, losing one block in each of two different pairs leaves exactly two pairs. Fix any live mate in a broken pair to zero. The product in that pair becomes a constant, possibly one. Keep the XOR of these constants.

For each intact block substitute its fresh input bit XOR the fixed parity for its free bit. This gives a bijection on the $2u$-bit cube. The selected output is now $\mathrm{IP}_u$ XOR one known bit, combining the broken products and the output orientation. Agreement on an original distribution would give no such guarantee on this restricted cube.

### 3.2. Output and gate count

If complementation is needed, write $S$ for the output score. Choose $\eta>0$ smaller than every strictly negative score's absolute value on its finite Boolean cube, or any $\eta>0$ if there are none. Use $-S-\eta$. Plain negation still accepts ties. This costs no extra gate. If desired, $S+\eta$ makes the original test strict. With minimum absolute score $v>0$ and fan-in $f$, approximating each coefficient including the bias within $v/(2(f+1))$ preserves signs. Doing this on each gate's full cube preserves the circuit by induction. Clearing denominators gives no small-weight guarantee.

Prune to the chosen output and fold constants, including zero-input gates. Each remaining gate has a distinct incoming occurrence to charge. At depth at most two, take $P=1$. Apply [(3)](#eq-3) at $u=m/2$ to the remaining gates, whose count is bounded by both the original gate count and $W$. The conditional exponential bounds follow for both costs.

After deeper circuits have been reduced to two levels, every nonoutput predecessor reads only raw bits. Even if direct top inputs required identities, one per distinct bit suffices. Under $W\le mD$ and $D\le m^{2/3}$ the resulting count obeys

<a id="eq-8"></a>

$$
 s\le W+2u\le mD+2k\le m^3\quad(m\ge2).                        \tag{8}
$$

Only this gate count is compared to [(4)](#eq-4). The wire bound concerns the original circuit.

## 4. Restricting a layer of real thresholds

Fix the history. A layer reads raw nonholes among at most $m$ slots. Write $a_{gj}$ for merged coefficients, $f_g$ for support sizes and $S_0=\sum_g f_g$. Ignore empty supports. Take $H\ge L^2$.

### 4.1. Assigning amplitudes

Process gates in a fixed order. Close $j$ when its squared load reaches $1/2$. Rank open support entries at $g$ by decreasing magnitude, breaking ties deterministically. At rank $t$ assign the nonnegative amplitude

<a id="eq-9"></a>

$$
 \lambda_{gj}^2=\min\{1/4,\sqrt{f_g/t}/H\}.                     \tag{9}
$$

Use zero elsewhere and keep ranks even after closure. The last increment is at most $1/4$, so the column load $\sum_g\lambda_{gj}^2$ stays below $3/4$. Gate $g$ adds at most $\sqrt{f_g}\sum_{t\le f_g}t^{-1/2}/H\le2f_g/H$. Thus at most $4S_0/H$ positions close. Every finally open position in the support was ranked at this gate.

### 4.2. A bound for short intervals

Fix the marks of §4.3. Draw independent uniform shifts $Z_g$ on $[-1,1]$, independent of marks. Given the shifts, fill unmarked nonholes (decoys) with independent bits $X_j$ of probabilities

<a id="eq-10"></a>

$$
 p_j=\tfrac12+\frac{T_j}{4(1+|T_j|)},\qquad
 T_j=\sum_g \operatorname{sgn}(a_{gj})\lambda_{gj} Z_g.          \tag{10}
$$

From marks and coefficients alone fix an interval $I$ of length $v>0$ and a decoy set $E$ with $|a_{gj}|\ge v$. For $\Lambda=\sum_{j\in E}\lambda_{gj}>0$ we claim

<a id="eq-11"></a>

$$
 \Pr\!\left[\sum_{j\ {\rm decoy}}a_{gj}X_j\in I\right]\le72/\Lambda. \tag{11}
$$

Reflect negative-weight bits at $g$ and translate $I$. Fix all shifts except $z=Z_g$. The resulting probabilities have form [(10)](#eq-10) with argument $c_j+\lambda_{gj}z$. Each derivative is at least $\lambda_{gj}/[4(2+|c_j|)^2]$. Before conditioning, $\mathbb E c_j^2=\sum_{h\ne g}\lambda_{hj}^2/3<1/4$. Independence here is conditional on the shifts.

For $I=[s,s+v)$ and reflected sum $Y$, let $F(z)=\Pr[Y\ge s\mid z]+\Pr[Y\ge s+v\mid z]$ with the other shifts fixed. Differentiate the finite product law. The term for a bit is its probability derivative times the expected increase in cutoffs passed on forcing that bit from zero to one. For $j\in E$ a hit at zero forces a pass of the upper cutoff when raised. A hit at one forces a miss of the lower cutoff when lowered. Thus, even with the other bits fixed, the increase dominates the hit probability. All remaining terms are nonnegative. Hence

<a id="eq-12"></a>

$$
 F'(z)\ \ge\ \Pr[Y\in I\mid z]\sum_{j\in E}
                 \frac{\lambda_{gj}}{4(2+|c_j|)^2}.              \tag{12}
$$

Since $0\le F\le2$, the uniform average of $F'$ is at most one. By weighted Cauchy–Schwarz the reciprocal of the sum in [(12)](#eq-12) is at most $4\sum_{j\in E}\lambda_{gj}(2+|c_j|)^2/\Lambda^2$. Now average over the other shifts. Since $\mathbb E(2+|c_j|)^2\le9$, this costs $36/\Lambda$. Cover a closed interval by two half-open intervals of the same length to obtain [(11)](#eq-11), including atoms at both endpoints.

### 4.3. Variation with one mark per group

For each group of $K\ge16$ slots including holes, mark one uniformly, independently across groups. Write $q=1/K$. A position is live if it is a marked, finally open nonhole. Set marked closed positions to zero. Every unmarked nonhole is a decoy even if it closed during allocation.

Let $\ell_g$ count live support entries of gate $g$. Write $V_g$ for the event that its answer is nonconstant on the whole live cube. The two estimates we need, with one absolute $M_0$, are

<a id="eq-13"></a>

$$
 \Pr(V_g)\le M_0 q\sqrt H,\qquad
 \mathbb E[\ell_g\,1_{V_g,\,\ell_g\ge2}]
       \le M_0 f_g q^2\sqrt H.                                  \tag{13}
$$

The first estimate controls what the gate sends to later levels. The second controls how many positions we may have to delete to remove it.

**Charging an interval to a live entry.** Fix the marks. The extreme live scores differ by the sum of the live magnitudes. For variation the decoy sum must lie in an interval of that length, placed without knowing the shifts or decoys. Cover it by consecutive pieces, one per live coefficient, of length its absolute value in a deterministic order. Charge each hit to its piece's rank $t$. At least one piece is hit on variation.

For the first estimate a rank must be marked, with probability $q$. For the second, on $\ell_g\ge2$ use $\ell_g\le2(\ell_g-1)$ for each charged piece. Expand the second factor over a distinct live support entry, with at most $f_g$ choices. The two specified positions are jointly marked with probability at most $q^2$, zero in a common group. It remains to sum conditional piece costs under either compatible mark requirement.

**When too few earlier entries are decoys.** Among $v'=t-1$ earlier ranks, fewer than half decoys means more than half were marked. At most two marks are forced. Any specified $j$ additional marks in unforced groups have probability at most $q^j$, including incompatible choices. For $v'\ge4$ the union bound over subsets costs at most $2^{v'}q^{v'/2-2}\le256\,2^{-v'}$ since $q\le1/16$. Charge one for each of the first four ranks. The exception charges, including rank one, sum to at most $4+32=36$.

**All other ranks.** For $t\ge2$ there are at least $(t-1)/2\ge t/4$ earlier decoys of magnitude at least the piece length. Each has amplitude at least $\min(1/2,(f_g/t)^{1/4}/\sqrt H)$. With the full mark pattern fixed, [(11)](#eq-11) now costs at most an absolute multiple of

<a id="eq-14"></a>

$$
 \frac1t+\frac{\sqrt H}{f_g^{1/4} t^{3/4}}.                    \tag{14}
$$

In detail, $576/t+288\sqrt H/(f_g^{1/4}t^{3/4})$ suffices. Sum using $1+\ln m\le2\sqrt H$ and $\sum_{t\le f_g}t^{-3/4}\le4f_g^{1/4}$. Including exceptions costs at most $2340\sqrt H$. Multiply by $q$ or $2f_gq^2$ as appropriate. Thus $M_0=8192$ works in [(13)](#eq-13). We never conditioned on finding a successful restriction.

## 5. Removing one level at a time

Suppose $W\le mD$ where $L^2\le D\le m^{2/3}$ for the fixed-depth argument. Choose $C_0,A_0,A_1\ge1$ with $A_0\ge16$, as specified below. Set

<a id="eq-15"></a>

$$
\begin{aligned}
 &P_0=1,\quad n_i=m/P_i,\quad T_i=DP_i,\quad B_0=D,\\
 &H_i=C_0 B_i,\qquad K_i=2^{\lceil\log(A_0 B_i^{3/2})\rceil},
 \qquad P_{i+1}=P_i K_i,\\
 &T_{i+1}=T_i K_i,\qquad B_{i+1}=A_1 T_i\sqrt{B_i}
                     \quad(0\le i<r).
\end{aligned}\tag{15}
$$

These parameters depend on $m,d,D$ and proof constants alone. Section 6 verifies $P_r\le m/2$ before any sampling, so all slot counts are integral. Use $P=P_r$ in §2.

**Invariant.** At step $i$ there are at most $d-i$ levels, at most $W$ wires and $n_i$ slots with $h_i$ holes. Write $R_i$ for the number of nonzero raw coefficients at all remaining levels, counted at their receivers after merging. Maintain $R_i\le n_iB_i$. Initially $h_0=0$ and $R_0\le W\le mD$. After pruning to one output, assign gates by longest paths and postpone the output to level $d$. Empty levels cost nothing. Remove levels in order, so the current bottom level reads only raw variables.

**Elimination.** Use §4 on that level with $S_0\le R_i$, $K=K_i$, $H=H_i$ and $q=1/K_i$. For every varying gate having at least two live support entries, fix all its live support to zero, taking the union across gates. Constants stay constant on a subcube. Every remaining nonconstant gate at this level depends on just one bit, so it is a signed literal. Substitute at each outgoing occurrence, using a bias adjustment and at most one raw coefficient. No unprocessed gate is expanded. Sharing and skips therefore cause no wire increase.

**Holes.** Condition on the past. Inherited holes cost $h_i q$ in expectation. Closed positions cost at most $4n_iB_iq/H_i$ by [(9)](#eq-9). Deletions cost at most $M_0n_iB_iq^2\sqrt{H_i}$ by [(13)](#eq-13), even with overlapping supports. Divide by $n_{i+1}=n_iq$ and use $K_i\ge A_0B_i^{3/2}$ to obtain

<a id="eq-16"></a>

$$
 \mathbb E\frac{h_{i+1}}{n_{i+1}}
 \le\frac{h_i}{n_i}+\frac4{C_0}+\frac{M_0\sqrt{C_0}}{A_0}.      \tag{16}
$$

**Raw occurrences.** A raw skip survives with probability at most $q$. Each outgoing occurrence of a gate on this level supplies a raw term only if its sender varied, with probability at most $M_0q\sqrt{H_i}$. These are disjoint types among at most $W$ occurrences. Charge every recipient of a shared sender. Since $n_iT_i=mD$, linearity of expectation gives

<a id="eq-17"></a>

$$
 \mathbb E R_{i+1}\le M_0 mD q\sqrt{H_i},\qquad
 \mathbb E\frac{R_{i+1}}{n_{i+1}B_{i+1}}
              \le\frac{M_0\sqrt{C_0}}{A_1}.                     \tag{17}
$$

**Joint choice.** Set $\delta=1/(8r)$. Choose $C_0$ first, then $A_0,A_1$ large enough for the three error terms of [(16)](#eq-16) and [(17)](#eq-17) to sum to at most $\delta$. Some outcome attains at most the expected sum of the ratios. Thus we can select

<a id="eq-18"></a>

$$
 \frac{h_{i+1}}{n_{i+1}}+
 \frac{R_{i+1}}{n_{i+1}B_{i+1}}\le\frac{h_i}{n_i}+\delta.        \tag{18}
$$

Inductively the right side is at most $(i+1)\delta\le1/8$. Both ratios are nonnegative. This proves the next raw budget and $h_r/n_r\le1/8<1/4$ without any independence assumption between receiver charges. After $r$ steps [(7)](#eq-7) and [(8)](#eq-8) apply.

## 6. Powers, lengths and contradiction

First ignore divisibility. For $D\ge1$, the parameter updates [(15)](#eq-15) give

<a id="eq-19"></a>

$$
 T_i=\Theta_d(D^{w_i}),\qquad B_i=\Theta_d(D^{b_i}),\qquad
 P_i=\Theta_d(D^{w_i-1}).                                       \tag{19}
$$

Indeed $K_i/(A_0B_i^{3/2})\in[1,2)$. Updating $T_i$ and $B_i$ therefore gives exactly the two exponent recurrences in [(1)](#eq-1), and $P_i=T_i/D$. At fixed depth the implicit factors are independent of the small constant $a$ below.

At each step $w_i+b_i$ doubles and $2w_i-3b_i$ is multiplied by $-1/2$. Their initial values are $2$ and $-1$. Solving gives

<a id="eq-20"></a>

$$
 w_i=(6\cdot2^i-(-1/2)^i)/5,\quad b_i=(4\cdot2^i+(-1/2)^i)/5,
 \qquad \rho\sim (10/3)\,2^{-d}.                                \tag{20}
$$

Thus $0<\rho\le2/3$ for $r\ge1$. Put

<a id="eq-21"></a>

$$
 D=a(m/L^{12})^\rho,\qquad
 n_r=m/P_r=\Theta_d\big(a^{-1/\rho} L^{12}\big).                 \tag{21}
$$

Choose $0<a\le1$ small enough that the lower bound in [(21)](#eq-21) exceeds $4JL^{12}$. Then take $m$ sufficiently large. At each fixed $d$ we have $L^2\le D\le m^{2/3}$ eventually. Every $B_i\ge D$ since $T_i\ge D$ and $B_i\ge1$.

The formal quotient $n_r$ exceeds two. Thus the dyadic product $P_r<m/2$ divides $m$, every prefix product divides $m$, and $k=m/(2P_r)$ is a power of two. This proves the required fit for the value of $m$ already chosen in §2.

For each circuit of cost at most $mD$, choose restrictions by [(18)](#eq-18). The choices may depend on that circuit and on earlier outcomes. By [(7)](#eq-7) and [(8)](#eq-8), two levels now compute exact inner product on $u>n_r/4>JL^{12}$ pairs with at most $m^3$ gates. This contradicts [(4)](#eq-4). Hence $W>mD$. Since $m=\Theta(N)$, the conditional fixed-depth bound [(2)](#eq-2) follows at every sufficiently large legal length.

<a id="eq-powers"></a>

| $d$ | $r$ | $w_r$ | $b_r$ | $\rho$ | Power $1+\rho$ | Log loss $12\rho$ |
|---|---|---|---|---|---|---|
| 3 | 1 | $5/2$ | $3/2$ | $2/3$ | $5/3$ | $8$ |
| 4 | 2 | $19/4$ | $13/4$ | $4/15$ | $19/15$ | $16/5$ |
| 5 | 3 | $77/8$ | $51/8$ | $8/69$ | $77/69$ | $32/23$ |

At depth four the first two radices have powers $3/2$ and $9/4$ of $D$. Their sum is $15/4$, giving gain $4/15$ and log loss $48/15=16/5$.

**An algebraic comparison.** For $w=w_{d-3}, b=b_{d-3}$ define a reference exponent by $\gamma^{-1}=2w-1+19b/14$. Then

<a id="eq-22"></a>

$$
 \gamma^{-1}-\rho^{-1}
 = (2w-1+19b/14)-(w+3b/2-1)=w-b/7>0,                           \tag{22}
$$

since $w\ge b>0$ by [(1)](#eq-1). Indeed $w_i-b_i$ starts at zero and the next difference is $b_i$. This compares exponents only. A larger power beats any fixed log loss at fixed depth. This calculation supplies no reduction for an alphabet confined to $S_3$ or for other prescribed tree labels.

## 7. Comparison using the ScaleShift restriction

This comparison assumes both note 000146, Theorem 1.1 [IP](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000146-inner-product-depth-two-threshold/tex/intro.tex#L5-L19), and Zhou and Li, *ScaleShift*, version 3, Theorem 4.1 [ZL](https://arxiv.org/pdf/2612.00239v3#page=6). The main bounds do not use the latter theorem. We show where the extra logarithms enter if that estimate replaces §4.

For $n_i\ge16$, maximum bottom read $D'\ge1$, fan-ins $f_g\ge2$ and independent Bernoulli survival at $1/n_i<q\le1/(80\ln n_i)$, use the conditional fixed-sign law of that theorem. In the notation of [(13)](#eq-13), the per-gate quantities $\Pr(V_g)$ and $\mathbb E[\ell_g1_{\{V_g,\,\ell_g\ge2\}}]$ are bounded respectively by

<a id="eq-23"></a>

$$
 O(L^7 q\sqrt{D'}),\qquad O(L^8 f_g q^2\sqrt{D'}).               \tag{23}
$$

Here $L\ge\log n_i$. Convert bits to signs by an affine substitution. If a gate varies it has a live input, and the gap between its fixed score and threshold cannot exceed the sum of its live absolute weights. The cited theorem bounds these necessary events.

Fix positions of bottom read above $C_0B_i$. At most $n_i/C_0$ are lost because the total read is at most $n_iB_i$. The remaining nonsingleton gates have $D'\le\lceil C_0B_i\rceil$. Treat zero supports as constants and use survival probability $q$ for singletons. Pad holes and trimmed positions by unread inputs to retain $n_i$ slots. If there is no nonsingleton gate, just sample the marks.

Modify the schedule [(15)](#eq-15) as follows, with $c_0$ a large fixed constant.

<a id="eq-24"></a>

$$
 K_i=2^{\lceil\log(A_0 B_i^{3/2} L^8)\rceil},\qquad
 B_{i+1}=A_1 T_i\sqrt{B_i}\, L^7,\qquad q=c_0/K_i.              \tag{24}
$$

A group with $z$ holes, including read trimming, has no usable sample with probability

<a id="eq-25"></a>

$$
 (1-q)^{K_i-z}\le z/K_i+\exp(-c_0),                              \tag{25}
$$

by convexity in $z$. The chord from $0$ to $K_i$ gives $(1-z/K_i)(1-q)^{K_i}+z/K_i$, and $(1-q)^{K_i}\le e^{-c_0}$.

Delete multiple-live varying supports as in §5. Then keep at most one remaining mark per group, fixing the others. Each newly emptied group costs a deletion. Using [(23)](#eq-23) in the accounting of [(16)](#eq-16) and [(17)](#eq-17) bounds the excess of the expected sum in [(18)](#eq-18) over $h_i/n_i$ by

<a id="eq-25a"></a>

$$
 C_0^{-1}+\exp(-c_0)
   +O\big(\sqrt{C_0}\,c_0^2/A_0+\sqrt{C_0}\,c_0/A_1\big).
$$

Division by $n_i/K_i$ accounts for the factors $c_0^2,c_0$ and the new powers in [(24)](#eq-24) cancel $L^8,L^7$. Choose $C_0,c_0$ and then $A_0,A_1$ for the same $\delta$.

Now $T_i=\Theta_d(D^{w_i}L^{s_i})$ and $B_i=\Theta_d(D^{b_i}L^{t_i})$, where

<a id="eq-26"></a>

$$
\begin{aligned}
 s_0=t_0&=0,\quad s_{i+1}=s_i+3t_i/2+8,\quad t_{i+1}=s_i+t_i/2+7,\\
 s_i&=9\cdot2^i-29/3+(2/3)(-1/2)^i,\\
 t_i&=6\cdot2^i-16/3-(2/3)(-1/2)^i.
\end{aligned}\tag{26}
$$

The sum is $15(2^i-1)$ and substitution verifies both updates. Set $D=a(m/L^{s_r+12})^\rho$. This again gives $n_r=\Theta_d(a^{-1/\rho}L^{12})$. Choose $a$ small as before. At fixed $d$, each $K_i$ grows by a positive power of $m$ up to logs, so eventually $q\le1/(80\ln n_i)$. Also $n_iq=c_0n_{i+1}\ge c_0n_r>1$ and $n_i\ge16$. This justifies the sizes and sampling range in advance. The contradiction now costs $(12+s_r)\rho$ powers of the log, namely $40/3$ and $154/15$ at depths three and four since $s_1=8$, $s_2=53/2$. With [(15)](#eq-15) both log exponents stay zero.

## 8. Constants independent of depth

Assume Theorem 1.1 of note 000146 [IP](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000146-inner-product-depth-two-threshold/tex/intro.tex#L5-L19). For each fixed encoding of §2 there are $a_*,N_*>0$ independent of $d$ such that every integer $d\ge3$, every legal $N\ge N_*$ and every exact circuit of depth at most $d$ satisfy

<a id="eq-27"></a>

$$
 W\ \ge\ a_* N\max\{1,(N/(\log N)^{12})^\rho\}.                 \tag{27}
$$

The proof must remove the condition $H\ge L^2$ used for the harmonic sum in [(14)](#eq-14) and control the constants hidden by [(19)](#eq-19). We address the two issues in turn.

### 8.1. Variation at every scale

Use [(9)](#eq-9) with $H\ge1$, preserving ranks and the closure rule. An incidence is capped when $\lambda_{gj}=1/2$. Define

<a id="eq-28"></a>

$$
 U_j=\sum_{g:\lambda_{gj}=1/2}\operatorname{sgn}(a_{gj})\lambda_{gj}Z_g,
 \qquad V_j=\sum_{g:0<\lambda_{gj}<1/2}
              \operatorname{sgn}(a_{gj})\lambda_{gj}Z_g,\qquad
 p_j=\tfrac12+\tfrac18\big(U_j+V_j/(1+|V_j|)\big).                \tag{28}
$$

The strict load bound $3/4$ allows at most two capped incidences per column. Thus $|U_j|\le1$ and $p_j\in[1/4,3/4]$. Here $V_j$ denotes a shift sum, distinct from the variation event $V_g$.

Independently mark each finally open nonhole with probability $0<q\le1/16$ to leave it live. These marks are independent of all shifts. Draw every other nonhole, including every closed position, as a decoy using [(28)](#eq-28) independently given the shifts. Multiple marks per group are allowed at this stage. We will also allow one specified finally open position to be removed and fixed to either value without recomputing any ranks or amplitudes.

Fix gate $g$, reflect negative coefficients and put $z=Z_g$. The reflected probabilities are nondecreasing in $z$. A cap has derivative $1/16$. Otherwise the derivative is at least $\lambda_{gj}/[8(2+|c_j|)^2]$, where $c_j$ is the reflected contribution to $V_j$ from other shifts, of second moment at most one. This lower bound also holds at caps with $c_j=0$. The proof of [(11)](#eq-11) and [(12)](#eq-12) therefore gives $144/\Lambda$ for closed intervals.

**Raising the capped bits.** On each realization the variation indicator equals the difference of the monotone gate at its all-high and all-low live endpoints. Raise the capped live bits first, then the others. For the first increment, condition on the other shifts and average over the marks. Let $G(z,\theta)$ for $0\le\theta\le1$ be the acceptance probability under independent reflected bit probabilities

<a id="eq-29"></a>

$$
 \begin{cases}
 (1-q)p_j^*+q\theta &\text{eligible and capped at this gate},\\
 (1-q)p_j^*         &\text{eligible and uncapped at this gate},\\
 p_j^*              &\text{closed},\\
 \text{fixed bit}   &\text{the optional removed position}.
 \end{cases}                                                       \tag{29}
$$

Here $p_j^*$ is the reflected decoy probability. Eligible means open, nonremoved and subject to a mark trial regardless of its outcome. Ignore zero weights. At each shift vector, independence of preliminary marks gives the expected first increment $G(z,1)-G(z,0)$. The endpoints need not be independent of one another.

Each partial derivative of a monotone gate's acceptance probability with respect to a bit probability is nonnegative by conditioning on the remaining bits. At eligible capped positions the derivatives in $\theta$ and $z$ are $q$ and $(1-q)/16$. Other positions have zero $\theta$ derivative and nonnegative $z$ derivative. Consequently

<a id="eq-30"></a>

$$
 0\le \partial_\theta G\le \frac{16q}{1-q}\,\partial_z G.         \tag{30}
$$

Integrate over $0\le\theta\le1$ and average uniformly over $-1\le z\le1$. Since $0\le G\le1$, the expected increment for all capped entries together is at most $8q/(1-q)$. Thinning to one mark per group before this step would invalidate the product law.

**Raising the other bits.** Now fix the marks, with capped live bits high. Apply the interval argument in §4.3 to the uncapped live ranks only. Any earlier unmarked rank is still a decoy, even if capped or subsequently closed, apart from the optional removed position. Given a live piece, at most one earlier decoy was lost deterministically and the other open ranks mark independently. The subset bound of §4.3 again costs at most 36 in total.

At a nonexceptional uncapped rank $t\ge2$ the earlier decoys have amplitude at least $(f_g/t)^{1/4}/\sqrt H$. Thus only the second term of [(14)](#eq-14) is needed. The charge is at most $576\sqrt H/(f_g^{1/4}t^{3/4})$, summing to $2304\sqrt H$. Multiply the piece charge by $q$ and add the capped increment. Since $36+2304+128/15<2350$, the first bound of [(13)](#eq-13) holds with constant $2350$ for all $H\ge1$, including the optional fixing.

**Multiple live inputs.** If the gate varies, choose an edge of the live cube across which its value changes. For every other live support coordinate, one of its two fixings preserves the edge. There are at least $\ell_g-1\ge\ell_g/2$ such coordinates when $\ell_g\ge2$. Pointwise,

<a id="eq-31"></a>

$$
 \ell_g 1_{V_g,\,\ell_g\ge2}
 \le 2\sum_{j\ {\rm live\ in\ support}}\sum_{e=0}^1
                         1_{\{g|_{j=e}\ {\rm varies}\}}.         \tag{31}
$$

Condition on a specified eligible $j$ being marked, costing $q$. All remaining marks and shifts have exactly the optional-removal law since the allocation preceded the marks. Sum over both fixings and all support coordinates. The factor is at most $4f_gq$, so $M_1=2^{14}$ works for both bounds of [(13)](#eq-13).

### 8.2. Summing the losses

In [(15)](#eq-15) let $D\ge1$. Replace $C_0,A_0,A_1$ at step $i$ by $C_i^*,A_i^*,E_i^*$, set $H_i=C_i^*B_i$ and take $q=c_i/K_i$. Use §8.1. Apply the elementary chord bound [(25)](#eq-25) with $z$ counting inherited holes and all closures. After deleting multiple-live varying supports, keep at most one marked survivor per group and fix the rest to zero. This restricts the cube and cannot create variation.

The accounting of [(16)](#eq-16) to [(18)](#eq-18) now bounds the expected excess over $h_i/n_i$ by

<a id="eq-32"></a>

$$
 4/C_i^*+e^{-c_i}+
 M_1\sqrt{C_i^*}\big(c_i^2/A_i^* + c_i/E_i^*\big).              \tag{32}
$$

The first two terms cover closures and empty groups. Each group lost next costs a deletion. The last two terms come from $M_1n_iB_iq^2\sqrt{H_i}/n_{i+1}$ and $M_1mDq\sqrt{H_i}/(n_{i+1}B_{i+1})$, using $n_{i+1}=n_i/K_i$ before selecting an outcome.

Take $\delta_i=2^{-i-5}$, $C_i^*=16/\delta_i$, $c_i=i+7$ and

<a id="eq-33"></a>

$$
 A_i^*=\max(16c_i,\,4M_1\sqrt{C_i^*}\,c_i^2/\delta_i),\qquad
 E_i^*=\max(1,\,4M_1\sqrt{C_i^*}\,c_i/\delta_i).                 \tag{33}
$$

Then $q\le1/16$ and each of the four charges in [(32)](#eq-32) is at most $\delta_i/4$, since $e^{-c_i}\le2^{-c_i}$. Select by [(18)](#eq-18) with $\delta_i$ replacing $\delta$. At every finite step the cumulative error is at most $\sum_{i\ge0}\delta_i=1/16$. Both the hole fraction and the raw budget are controlled for any finite number of steps.

### 8.3. Dyadic rounding and the length cutoff

Set $u_i=\log(T_i/D^{w_i})$ and $v_i=\log(B_i/D^{b_i})$. They start at zero and remain nonnegative. Equations [(1)](#eq-1), [(15)](#eq-15) and [(33)](#eq-33) give, with rounding error $0\le e_i<1$,

<a id="eq-34"></a>

$$
 u_{i+1}=u_i+3v_i/2+\log A_i^*+e_i,\qquad
 v_{i+1}=u_i+v_i/2+\log E_i^*.                                  \tag{34}
$$

The sum at $i+1$ is bounded by twice the previous sum plus $C(i+1)$ for an absolute $C$. For example, with $M_1=2^{14}$ we have $C_i^*=2^{i+9}$ and the second entries of both maxima in [(33)](#eq-33) dominate. Their product is $2^{51+3i}(i+7)^3$. Including rounding, the additive cost is at most $52+3i+3\log(i+7)\le61+6i\le61(i+1)$. Here one can use $i+7\le 8\cdot2^i$.

Divide by $2^{i+1}$ and sum, using $\sum_{i\ge0}(i+1)2^{-i-1}=2$. This yields $u_r\le u_r+v_r\le2C\,2^r$. By [(20)](#eq-20), $w_r\ge2^r$, hence $w_r-1\ge2^{r-1}$ for $r\ge1$. With $M=2^{4C}$, for example $2^{244}$, we obtain

<a id="eq-35"></a>

$$
 P_r=T_r/D\le (MD)^{w_r-1}.                                     \tag{35}
$$

Choose $0<a<1/M$ with $(Ma)^{-3/2}>4J$, for instance $a=(8JM)^{-1}$. Put $D=a(m/L^{12})^\rho$. If $D<1$, then $W\ge m>mD$ already. Otherwise [(35)](#eq-35) gives

<a id="eq-35a"></a>

$$
 n_r\ge (Ma)^{-(w_r-1)} L^{12}\ge (Ma)^{-3/2} L^{12}>4J L^{12}.
$$

Thus $P_r<m/2$ and all required divisions are integral before sampling, just as in §6. Also $D\le m^{2/3}$. Under $W\le mD$, equations [(7)](#eq-7), [(8)](#eq-8) and the joint choices [(18)](#eq-18) contradict [(4)](#eq-4).

In both cases $W\ge m$ and $W\ge mD$. Since $\beta N\le m\le N$, $L\le\log N$ and $0<\rho\le2/3$, one may take $a_*=\min(\beta,a\beta^{5/3})$. It suffices to choose $N_*$ so the encoding fit holds and $m\ge2$. Neither constant depends on depth. This proves the conditional bound [(27)](#eq-27).

**How the restrictions are chosen.** The fit and the block positions are fixed for a length and a depth before looking at the circuit. Each choice in [(18)](#eq-18) may then depend on the circuit and history. The argument never needs a restriction that works simultaneously for different circuits.

There is also a fixed-depth selection argument by stopping. Suppose that at each good history the expected next raw ratio and the expected increase in hole fraction are each at most $\varepsilon$. Stop when the raw ratio exceeds one. Conditional Markov bounds the probability of a stop by $r\varepsilon$ in total. Counting stopped paths with zero mass, the expected final hole fraction is at most $r\varepsilon$ by induction. The probability of a stop or a hole fraction at least $1/4$ is thus at most $5r\varepsilon<1$ for $\varepsilon<1/(5r)$. This calculation, like the choice by a sum, makes the estimates before testing for success.

## 9. Scope and comparisons

### 9.1. The threshold for bootstrapping

Chen and Tell [CT](https://eccc.weizmann.ac.il/report/2018/199/download/#page=3), Theorem 2 and Corollary 3, give a sufficient separation criterion. Fix one problem from balanced formula evaluation, the $S_5$ word problem and width-five directed connectivity. For every real $c>1$, there must be infinitely many constant depths $d$ at which computing that problem requires more than $n^{1+c^{-d}}$ wires, for $n$ input bits. The comparison is with nonuniform threshold families. Arbitrarily large hard lengths at each such depth suffice to exclude an eventual upper bound. The functional outputs in §2 cover the product versions. Specifying behavior on invalid codes cannot avoid a bound on legal inputs.

The conditional gain in [(20)](#eq-20) is $\Theta(2^{-d})$. For any fixed $d$ the log divisor absorbs into an arbitrarily small loss of gain. In particular, for $c\ge2$ we have $\rho_d>c^{-d}$, so the wire bound exceeds that power eventually. For each $1<c<2$, however, $\rho_dc^d\sim(10/3)(c/2)^d\to0$. For example, at $c=3/2$ the comparison already fails at depth five, where $8/69<(2/3)^5$. The failure persists since $w_{r+1}-1-2(w_r-1)=1+(-1/2)^r/2>0$. Thus even removing the log loss would leave the bootstrapping hypothesis unmet.

### 9.2. Which ingredients transfer

Tesson and Thérien [TT](https://www.uni-ulm.de/fileadmin/website_uni_ulm/iui.inst.190/Mitarbeiter/toran/beatcs/column88.pdf) give a four-letter reduction for group products in the proof sketch of their Theorem 8. For a commutator of order two it tests whether the inner product vanishes. A public discussion [OG](https://opengoat.com/c/pnp/s/ed4d20233b22cf38b841831b2ca71c86908a3412a6e64511fe07fa111f952c3d) also proposed projecting binary inner product into $S_5$. The involutions in §2 let a whole block contribute its parity by repetition. Keeping the positions of those blocks through restriction is a separate step.

The parity results of Impagliazzo, Paturi and Saks [IPS](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/ImpagliazzoPaturiSaks_1997_siamjc.pdf#page=11) and Zhou and Li [ZL](https://arxiv.org/pdf/2612.00239v3#page=7) apply through a simpler projection. One can just choose between the identity and a transposition at each position. Wang and Zhang's strict slicing bound [WZ](https://arxiv.org/pdf/2612.20555v1#page=2) and Lemma C.1 of [ZL](https://arxiv.org/pdf/2612.00239v3#page=19) give a nearly quadratic bottom-wire bound at depth two for parity. Our proof instead needs the assumed gate obstruction for inner product. See the companion comparison for the powers and hypotheses in each case.

## 10. A distributional bound for uniform $A_5$ words at depth three

Version 0.2.0 adds a separate distributional theorem for uniform words over $A_5$ at depth at most three. Its statement and full proof are in [UNIFORM.md](UNIFORM.md) and Section 10 of the [PDF](../report/report.pdf). It assumes Theorem 10.1 of note 000146. It is not an exact bound, it concerns only the uniform distribution and depth at most three, and it entails no class separation. It does not meet the criterion of §9.1. The exact theorems above are unchanged.

## 11. Verification status

One independent blind AI referee found that the deduction holds assuming Theorem 1.1 of note 000146. No human referee has reviewed the proof. Novelty is unknown. This release contains no machine-checked proof.

The accompanying programs check finite instances, including a signed threshold circuit with repeated input wires and an exact comparison of independent and exclusive marks at equal marginals. The checks cannot establish an asymptotic claim or validate the imported theorem.

For the distributional theorem of §10, one independent blind AI referee reviewed the argument on paper and found that the deduction holds given the probabilistic sign-rank theorem of note 000146. No human referee has reviewed this proof. There is no machine-checked proof of this transfer. Novelty is unknown. Its programs check the sampling identity at small lengths, the commutator words and finite instances of the estimates. They cannot establish the asymptotic statement or validate the imported theorem.

## 12. AI use

The proofs, finite checks and the version 0.1.0 report were drafted by AI research agents (OpenAI GPT-6.3 Astra) working under the author's direction. The Section 10 theorem was drafted by a further Astra instance. Each of the two deductions was refereed blind by a separate agent instance, without access to the drafting agents' notes, which also checked prior work. The version 0.2.0 text was written by Claude Opus 5.5 (Anthropic) from the reviewed proofs, and a further Astra instance compared it line by line with the reviewed proofs and the referee reports. Its corrections are applied in this release. Claude Opus (Anthropic) coordinated the agents, assembled the release files and reran the reproduction checks. The imported theorem of note 000146 was not audited in this work. The author chose the problem, set the review and release requirements, and is responsible for the content.

## References

- Claude. [*Inner Product Is Hard for Depth-Two Threshold Circuits*](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000146-inner-product-depth-two-threshold/tex/intro.tex#L5-L19). Note 000146, December 2026. Theorem 1.1, p. 2. Revision `a9d52cd52f439085d5bcb306a8c318cd258878e9`.
- Claude. [*Inner Product Is Hard for Depth-Two Threshold Circuits*](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000146-inner-product-depth-two-threshold/tex/threshold.tex#L5-L10). Note 000146, December 2026. Section 10, Theorem 10.1. Revision `a9d52cd52f439085d5bcb306a8c318cd258878e9`.
- Alman and Williams. [arXiv:1611.05558v2](https://arxiv.org/pdf/1611.05558v2#page=17), Appendix D, Theorem D.1.
- Chen and Tell. [*Bootstrapping Results for Threshold Circuits “Just Beyond” Known Lower Bounds*](https://eccc.weizmann.ac.il/report/2018/199/download/#page=3). STOC 2019. ECCC TR18-199, Theorem 2 and Corollary 3, p. 3. [DOI 10.1145/3313276.3316333](https://doi.org/10.1145/3313276.3316333).
- Impagliazzo, Paturi and Saks. [*Size–Depth Tradeoffs for Threshold Circuits*](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/ImpagliazzoPaturiSaks_1997_siamjc.pdf#page=11). SIAM Journal on Computing 26, 693–707, 1997. Section 6, Theorem 3.
- [*OpenGoat public discussion*](https://opengoat.com/c/pnp/s/ed4d20233b22cf38b841831b2ca71c86908a3412a6e64511fe07fa111f952c3d). 8 December 2026. Entries 371731, 369114 and 369113.
- Pascal Tesson and Denis Thérien. [*Bridges between Algebraic Automata Theory and Complexity Theory*](https://www.uni-ulm.de/fileadmin/website_uni_ulm/iui.inst.190/Mitarbeiter/toran/beatcs/column88.pdf). Bulletin of the EATCS 88, 37–64, 2006. Proof sketch of Theorem 8.
- Werby. [Hexagon preprint 2612.02955v3](https://hexagonmath.org/pdf/2612.02955v3), on adaptive comparison trees and inner product. Theorem 1.1 and Section 2.
- Wang and Zhang. [*Hypercube Edge Slicing: An $n^{1-o(1)}$ Lower Bound*](https://arxiv.org/pdf/2612.20555v1#page=2). arXiv:2612.20555v1. Theorem 1.1, (3).
- Zhou and Li. [*ScaleShift: Base-Two Wire Lower Bounds for Threshold Circuits*](https://arxiv.org/pdf/2612.00239v3#page=6). arXiv:2612.00239v3, 14 December 2026. Theorems 4.1, 5.1. Appendix C, Lemmas C.1, C.2 and Remark C.5.
