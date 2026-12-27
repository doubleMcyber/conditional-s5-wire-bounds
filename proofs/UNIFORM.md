# 10. A distributional bound for uniform $A_5$ words at depth three

Preliminary technical report, version 0.2.0, Section 10. [PDF](../report/report.pdf) · [Source](../report/report.tex) · [Sections 1 to 9 and 11 to 12](PROOF.md) · [Display crosswalk](CROSSWALK.md#version-020-section-10) · [Prior work](../PRIORART.md#distributional)

Version 0.2.0 adds this section. It states and proves one distributional theorem, separately from the exact theorems of Sections 1 to 8, which are unchanged. Its premise is a different theorem of note 000146, the probabilistic sign-rank theorem quoted in [§10.6](#import). Logarithms have base two. The displays of this section carry the tags (A1) to (A14), and the run-in step numbers 1 to 21 are used for cross-references.

## 10.1. Statement and scope

<a id="step-1"></a>

**1.** Put $G=A_5$ and $F(p)=[p(1)<p(2)]$. Draw $g_1,\ldots,g_m$ independently and uniformly from $G$, with product $g_1\cdots g_m$ acting rightmost first, $(gh)(x)=g(h(x))$. Encode each letter by the six bits, least significant first, of its index starting at zero in lexicographic order on even permutations, written as tuples $(p(1),\ldots,p(5))$. Only legal inputs are used.

**Distributional theorem.** Assume the probabilistic sign-rank theorem of note 000146 [SR](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000146-inner-product-depth-two-threshold/tex/threshold.tex#L5-L10), quoted in [§10.6](#import). There are constants $c_0>0$ and $m_0$, depending only on the constant $c$ of that theorem, such that for all $m\ge m_0$ and all $0<\alpha\le1/2$ the following holds. Every threshold circuit of depth at most three whose output agrees with $F(g_1\cdots g_m)$ with probability at least $1/2+\alpha$ has wire count

<a id="eq-A1"></a>

$$
W\ \ge\ c_0\max\left\{m,\
 \frac{m^2\alpha^{48}}{\log^8(2/\alpha)\log^{24}m}\right\}.
\tag{A1}
$$

Independently of the imported theorem, $W\ge m$ for every $m\ge2$ at any positive advantage. At $\alpha=m^{-1/144}$ the bound [(A1)](#eq-A1) gives $W=\Omega(m^{5/3}/\log^{32}m)$, as computed in Step 21.

**Scope.** This is a statement about one input law, the uniform law on legal words of length $m$, and about depth at most three. It is not an exact bound. It gives no bound for other input distributions or at other depths. It is also not an average-case form of the theorems in Sections 1 to 8, which concern exact computation with other codes and targets. It entails no class separation. A fixed polynomial gain at one depth does not meet the Chen and Tell criterion of [§9.1](PROOF.md#91-the-threshold-for-bootstrapping), which asks that one problem need more than $n^{1+c^{-d}}$ wires at infinitely many depths $d$ for every $c>1$.

<a id="step-2"></a>

**2.** The model is that of [§1](PROOF.md#1-model-and-conditional-result). A wire is one receiving occurrence, including skips, repeated sources and all uses of a shared gate. Depth counts gates on a path. There is no uniformity, fan-in, weight-size or margin assumption. Write each gate as $[S\ge0]$ for affine $S$ on Boolean inputs. A strict test can be made weak by decreasing its score by a sufficiently small positive number. To complement a weak test use $[-S-\epsilon\ge0]$ with $\epsilon>0$ smaller than the magnitude of every negative score, or any positive value if none exists. Both changes use finiteness of the gate cube. Fold constants and prune unused gates. If a letter is never read, conditioning on all the others leaves a uniform product. Its label is fair by right multiplication by $H=(12)(34)$. Thus $W\ge m$ for any positive advantage at $m\ge2$. A direct output wire or constant alone cannot have such advantage. When $m\ge2$ this includes a raw input used as the output with no gate, since such a projection also leaves a letter unread.

The linear bound starts at $m=2$. At $m=1$ the true ranks are 0–11, 15–23, 30–35 and 45–47. The bit of weight two is one at 17 of those ranks and at 30 ranks in all, so taking it directly as the output agrees on 34 of the 60 letters with $W=0$.

## 10.2. An exact uniform sampling identity

<a id="step-3"></a>

**3.** For fixed $c_1,\ldots,c_m\in G$, choose independent uniform $r_0,\ldots,r_{m-1}\in G$, set $r_m=1_G$, and put

<a id="eq-A2"></a>

$$
g_j=r_{j-1}c_j r_j^{-1}.
\tag{A2}
$$

The inverse recursion $r_{j-1}=g_j r_j c_j^{-1}$ proves bijectivity onto $G^m$. Fixing both endpoints instead would give only a uniform product fiber. The product in [(A2)](#eq-A2) is $r_0 c_1\cdots c_m$. If the unmasked product $c_1\cdots c_m$ equals $H^z$ for a bit $z$, then

<a id="eq-A3"></a>

$$
F(g_1\cdots g_m)=F(r_0)\oplus z.
\tag{A3}
$$

This uses the swap of positions 1 and 2 on the right for every $r_0$.

<a id="step-4"></a>

**4.** Suppose each $c_j$ is a constant or depends on just one control bit, possibly repeated elsewhere. For each fixed mask in [(A2)](#eq-A2), every coded input bit is constant, a control or its complement. At a receiver an input bit with values $b_0,b_1$ becomes $b_0+(b_1-b_0)w$ for a single control $w$. Substitution at each receiver therefore costs at most the original occurrences, with constant terms absorbed in the intercept. There is no depth increase. For any law on the controls independent of the masks, the success probability averaged over masks and controls equals the original uniform-word success, by the bijection for each fixed control string. Fix a mask with at least this success. For unmasked product $H^z$, adjust the top gate by the phase $F(r_0)$ from [(A3)](#eq-A3). This argument never conditions the uniform words on an unmasked promise.

## 10.3. The projected target and the allocation of reads

<a id="step-5"></a>

**5.** Set $A=(13)(24)$, $B=(123)$, $D=(14)(23)$. All lie in $G$. Use $[U,V]=U^{-1}V^{-1}UV$. Conjugating by $B^{-1}$ sends $A$ to $D$ and $D$ to $H$. Since $AD=H$ and $DH=A$, we have

<a id="eq-A4"></a>

$$
[A,B]=H,\qquad [D,B]=A.
\tag{A4}
$$

For $(a,b)\in\{0,1\}^2$ the four-letter word $U^{-a}B^{-b}U^a B^b$ is the identity unless both bits are one, when it equals $[U,B]$. This uses the inverse of the three-cycle in its first occurrence. It is the two-bit construction in the proof of Theorem 8 of Tesson and Thérien [TT](https://www.uni-ulm.de/fileadmin/website_uni_ulm/iui.inst.190/Mitarbeiter/toran/beatcs/column88.pdf).

<a id="step-6"></a>

**6.** Let $k\ge2$ be even. Take $t\ge16$ a multiple of eight with $10kt\le m$ and $k\le2^{t/8}$. Use independent fair bits $u_{ij},v_{ij},y_i$, $1\le i\le k$, $1\le j\le t$, and set

<a id="eq-A5"></a>

$$
X_i=\bigoplus_{j=1}^t u_{ij}v_{ij},\qquad
 Z=\bigoplus_{i=1}^k X_i y_i.
\tag{A5}
$$

For each $i$, concatenate $t$ of the inner words from Step 5 with $U=D$, $(a,b)=(u_{ij},v_{ij})$. Their product is $A^{X_i}$. Follow this by $t$ slots containing one $B^{-y_i}$ and otherwise identities. Repeat the same inner word with the same controls. End with $t$ slots containing one $B^{y_i}$ and otherwise identities. The two inner copies agree and $A^{-1}=A$, so the product is $H^{X_i y_i}$. Concatenation over $i$ and identity padding on the right give $H^Z$. There are $10t$ letters per index. No coded input reads a computed $X_i$.

<a id="step-7"></a>

**7.** Before masking, assign each physical letter the total number of raw occurrences of its six bits in the given circuit, summed over all receivers. In each of the $2k$ disjoint $t$-slot intervals of Step 6 use a position of least cost for the nontrivial letter. The sum of these costs is at most $W/t$ by comparison with each interval average. Apply Steps 3 and 4 to this circuit-dependent layout. The fixed projected circuit predicts $Z$ with agreement at least $1/2+\alpha$ under the independent $u,v,y$ law and has at most $W/t$ raw occurrences of the $y_i$ in total. The read bound holds for every mask, so selecting for agreement cannot spoil it. There is no restriction on subsequent fan-out.

## 10.4. Making every first-level output one-sided

<a id="step-8"></a>

**8.** Suppose $W\le t^2/64$. Take the nonoutput gates with only raw predecessors as level one. Each such gate $h$ reading $d_h\ge1$ distinct $y$ bits has the form

$$
[a_h(u)+b_h(v)\ge \theta_h(y)].
$$

There are at most $2^{d_h}$ different right sides. A binary search in their sorted distinct values determines the whole function of $y$ by locating the number of cutoffs at most the left side. There are at most $2^{d_h}+1$ possible counts. This costs at most $d_h+1\le2d_h$ queries $[a(u)\ge b(v)]$, allowing dependence on earlier answers. Equality passes the cutoff. Concatenating the searches needs at most

<a id="eq-A6"></a>

$$
Q=2\sum_h d_h\le 2W/t\le t/32
\tag{A6}
$$

queries on any path. They never inspect the sampled $y$. This is a decision procedure for a partition, with no gates added to the circuit.

<a id="step-9"></a>

**9.** Simulate the searches by a deterministic communication transcript between the holders of $u$ and $v$, truncating as in Step 10. Work on the current nonempty rectangle $U\times V$, initially the whole space. Conditional on this transcript the two inputs are independent and uniform on their sets. For the current query $[a(u)\ge b(v)]$, fix a median $s$ of $a(U)$, counting multiplicities. Both parties know the rectangle, the query and the rule for picking the median. One round has two bits.
* Send whether $b(v)\le s$.
* If yes, send whether $a(u)\ge s$. A yes certifies answer 1. If no to the first bit, send whether $a(u)\le s$. A yes certifies answer 0.
On failure repeat the query on the refined rectangle. Each pair of messages cuts out a rectangle. Conditional on the first message, the failure side has at most half the $u$'s, even with ties. This is a median partition of the kind used for comparison trees by Werby [We](https://hexagonmath.org/pdf/2612.02955v3), §2. We use the following elementary bound to keep the full transcript.

<a id="step-10"></a>

**10.** Allow $r=t/8$ rounds, padding after completion by deterministic successful rounds. If $S$ counts successes, the conditional expected factor $2^{-\Delta S}$ is at most $3/4$ at every round. Iteration gives $\mathbb E\,2^{-S}\le(3/4)^r$. Failure to finish requires $S<r/4$ by [(A6)](#eq-A6). Its probability is at most

<a id="eq-A7"></a>

$$
2^{r/4}(3/4)^r\le 2^{-r/8}=2^{-t/64}.
\tag{A7}
$$

For the inequality raise the base comparison to the eighth power and use $3^8<2^{13}$. At most $4^r=2^{t/4}$ transcripts occur. Discard also those with probability below $2^{-t/2}$, of total mass at most $2^{-t/4}$. Call the remaining completed transcripts good. On each good rectangle every first-level gate that reads $y$ has a fixed truth table as a function of $y$. Others depend only on $u,v$. The $y$'s are still independent fair bits independent of $u,v$.

## 10.5. Conditional distribution and one compatible choice

<a id="step-11"></a>

**11.** For a nonempty $J\subseteq[k]$, the matrix over rows $u$ and columns $v$ of $(-1)^{\oplus_{i\in J}X_i}$ is, up to ordering, a tensor product of $|J|$ Walsh matrices and $k-|J|$ all-ones matrices of side $2^t$. The first have operator norm $2^{t/2}$ by orthogonality and the second $2^t$. Thus the norm divided by the side $2^{kt}$ is $2^{-t|J|/2}$. Testing against the two rectangle indicators gives, for a transcript of mass $\mu$,

<a id="eq-A8"></a>

$$
\left|\mathbb E[1_{U\times V}(-1)^{\oplus_{i\in J}X_i}]\right|
 \le \sqrt\mu\, 2^{-t|J|/2}.
\tag{A8}
$$

Indeed the indicator norms multiply to $2^{kt}\sqrt\mu$, and the expectation divides by $2^{2kt}$.

<a id="step-12"></a>

**12.** Expand $1_{X=x}=2^{-k}\prod_i(1+(-1)^{X_i+x_i})$. On each good transcript $\tau$, [(A8)](#eq-A8) gives, simultaneously for every $x$,

<a id="eq-A9"></a>

$$
|2^k\Pr[X=x\mid\tau]-1|
 \le \mu^{-1/2}\big((1+2^{-t/2})^k-1\big)
 \le 2k\,2^{-t/4}.
\tag{A9}
$$

The last inequality uses $\mu\ge2^{-t/2}$ and $e^z-1\le2z$ for $0\le z=k2^{-t/2}\le1$. The bound is at most $1/2$ by Step 6, so every $x$ occurs. Total variation from uniform is at most $k2^{-t/4}$. This is a joint bound on all $k$ bits even though a transcript can couple different blocks within $u$ or within $v$.

<a id="step-13"></a>

**13.** Put $\epsilon=2^{-t/64}+(k+1)2^{-t/4}$ and suppose $\alpha>\epsilon$. The probability of correct prediction on good transcripts is at least $1/2+\alpha-2^{-t/64}-2^{-t/4}$, counting discarded inputs as failures. Some good transcript has conditional agreement at least that high. Fix it. For each $x$, choose a pair $(u(x),v(x))$ in this rectangle giving $X=x$ that maximizes success over uniform $y$. This can only increase agreement under the conditional law of $X$, since $y$ is independent. Replacing this law by uniform costs at most the variation in Step 12. We have obtained agreement

<a id="eq-A10"></a>

$$
1/2+\beta,\qquad \beta\ge\alpha-\epsilon,
\tag{A10}
$$

with $\mathrm{IP}_k(x,y)$ under independent uniform $x,y$. The choice depends on $x$ alone. The same transcript supplies the gate simplification and the error estimate.

**Order of the choices.** Fix $m,\alpha$, then a circuit meeting the premise. The parameters in Step 20 depend only on $m,\alpha$ and constants. If the wire cap holds, choose the low-read positions for that circuit, then one mask by averaging, then build the deterministic search on the resulting circuit. The search observes only $u,v$. No selected object depends on a sampled column. Write $D_0=2^{-t/64}+2^{-t/4}$, let $a_\tau$ be the conditional agreement on a transcript $\tau$ and $\mu_\tau$ its mass. Then

$$
\sum_{\tau\ \mathrm{good}}\mu_\tau a_\tau\ \ge\ 1/2+\alpha-D_0>0,
$$

and the largest good $a_\tau$ is at least this sum, since the good masses add to at most one. Fix that transcript, let $\nu$ be its law of $X$, and let $C'$ denote the projected circuit. Put

$$
b_x=\max_{\substack{(u,v)\in\tau\\X(u,v)=x}}
    2^{-k}\sum_y [C'(u,v,y)=\mathrm{IP}_k(x,y)],
$$

a maximum over a nonempty finite set by Step 12. Since $y$ is independent even conditional on a particular pair,

$$
a_\tau\ \le\ \sum_x\nu(x)b_x\ \le\ 2^{-k}\sum_x b_x+\|\nu-\mathrm{Unif}\|_{\mathrm{TV}}.
$$

The second inequality follows by summing the positive entries of $\nu-\mathrm{Unif}$, using $0\le b_x\le1$. The maximizing pair is chosen once for each row. It is an index map into one rectangle, with no claim about a small circuit for that map.

<a id="step-14"></a>

**14.** Every raw signal and every first-level output on this choice is a function of $x$ alone or of $y$ alone. Each remaining nonoutput gate has predecessors only among these signals, by depth at most three and pruning. Its output therefore has the form $[a(x)\ge b(y)]$ with arbitrary real functions on the two sides. A one-sided Boolean signal going straight to the top is also such a comparison. The final answer is one real threshold of at most $W$ comparisons, charging each incoming occurrence at the top. This handles a shared bottom gate even if every remaining gate reads it. The choices in Step 13 are mathematical row selections. They need not be computed by threshold gates. In particular, we have not obtained an ordinary threshold of affine tests on the $2k$ raw bits.

<a id="import"></a>

## 10.6. The imported theorem and its use for comparisons

**The imported theorem.** Note 000146 writes $H_n$ for the Walsh–Hadamard matrix with entry $(-1)^{\mathrm{IP}_n(x,y)}$ in row $x$ and column $y$, and its logarithms have base two. The following is Theorem 10.1 of note 000146, in its §10, *Sign rank and threshold circuits* [SR](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000146-inner-product-depth-two-threshold/tex/threshold.tex#L5-L10).

<a id="eq-sr"></a>

> There is a constant $c>0$ such that the following holds for all even $n\ge2$, all integers $R\ge1$, and all real $B\ge2$, $\gamma>0$ and $p$. Let $P$ be a random real $2^n\times2^n$ matrix that always has rank at most $R$ and entries of absolute value in $[1,2^B]$. Suppose that $\Pr[P(x,y)>0]$ is at least $p+\gamma$ whenever $H_n(x,y)=1$ and at most $p$ whenever $H_n(x,y)=-1$. Then
>
> $$
> \gamma^{-6}\,\log(2/\gamma)\,(\log B)^2\,\log(2R/\gamma)\;\ge\; c\,n^{1/4}.
> $$

The constant $c$ is unspecified. We assume this statement without reproving or auditing it. The index $n$ must be even. Theorem 1.1 of the note, used in Sections 1 to 8, would not suffice here, since Step 14 leaves arbitrary comparisons at the bottom rather than affine gates.

<a id="step-15"></a>

**15.** Write $H_k(x,y)=(-1)^{\mathrm{IP}_k(x,y)}$. In this subsection $B$ denotes the bound on binary orders of magnitude, not the three-cycle of Step 5. For even $k\ge2$, suppose a random real matrix $P$ always has rank at most an integer $R\ge1$ and $1\le |P(x,y)|\le2^B$ everywhere, for $B\ge2$. If for every entry the probability of positivity is at least $p+\gamma$ where $H_k=1$ and at most $p$ where $H_k=-1$, with $\gamma>0$, then by the quoted theorem with $n=k$,

<a id="eq-A11"></a>

$$
c k^{1/4}\le\gamma^{-6}\log(2/\gamma)\log^2 B\log(2R/\gamma).
\tag{A11}
$$

This is the external premise. The next three steps spell out the comparison version of the reduction in §10.3 of the note. Compare also Alman and Williams [AW](https://arxiv.org/pdf/1611.05558v2#page=17), Appendix D.

<a id="step-16"></a>

**16.** Let $s-1$ be the number of incoming comparison bits at the top, so $s\le W+1$. In one comparison replace all values of $a,b$ by zero-based ranks in the joint list of distinct values. At most $2^{k+1}$ ranks occur. Write them in $k+1$ bits from most significant to least. The weak comparison is the equality indicator plus the sum over $j$ of prefix-equality through $j-1$ times $a_j(1-b_j)$. This counts only the first differing bit and includes ties. Replace each equality by equality after a uniform random map of strings of the appropriate length into $q=\lceil 2s(k+2)/\beta\rceil$ buckets, the same map on both sides. This gives an integer matrix $T_i$ with entries in $[0,k+2]$. Each bucket equality is a sum of $q$ products of a row indicator and a column indicator, and the bit factors only scale rows and columns. Hence $\operatorname{rank}(T_i)\le(k+2)q$. At each fixed pair, the union bound over all tests and occurrences gives probability at most $s(k+2)/q\le\beta/2$ of any error.

<a id="step-17"></a>

**17.** For the top threshold function $o$ on $s-1$ bits choose integers $w_0,\ldots,w_{s-1}$ with $|w_i|\le s!$ and

$$
(-1)^{o(z)}\big(w_0+\textstyle\sum_i w_i z_i\big)\ge1
$$

on its entire Boolean cube. To see this, add a sufficiently small positive offset to the weak score so even ties become strictly positive. Negate and scale this score to unit margin. The constraint rows $(-1)^{o(z)}(1,z)$ span $\mathbb R^s$ by the zero and unit vectors. Until the tight rows span, move orthogonally to them in a direction decreasing some slack until the first new constraint binds. This increases the tight rank and preserves feasibility. Solve the resulting nonsingular system and multiply by the absolute determinant. Cramer's rule and the determinant expansion give the stated bound, with a positive integer scaling factor. This argument imposes no restriction on the original weights.

Form $P'=1+2(w_0+\sum_i w_iT_i)$ entrywise. Every entry is an odd integer, even on a collision. We may take

$$
R=1+(s-1)(k+2)q,\qquad
 B=\max\{2,\lceil\log(1+2s\cdot s!(k+2))\rceil\}.
$$

The sign is $(-1)^{o}$ whenever all comparisons are right, so average sign success against $H_k$ is at least $1/2+\beta/2$.

<a id="step-18"></a>

**18.** For independent uniform $a,b\in\{0,1\}^k$, independent of the maps, put

<a id="eq-A12"></a>

$$
P(x,y)=(-1)^{a\cdot y+x\cdot b+a\cdot b}\,
             P'(x\oplus a,y\oplus b).
\tag{A12}
$$

The phase factors into row and column signs and a constant, preserving rank and magnitudes. Bilinearity gives the same identity for $H_k$ with $P'$ replaced by $H_k$. At every fixed entry the translated indices are uniform, so [(A11)](#eq-A11) applies with $p=1/2-\beta/2$, $\gamma=\beta$. Since $\log B=O(\log(2sk))$ and $\log(2R/\beta)=O(\log(2sk/\beta))$, we obtain

<a id="eq-A13"></a>

$$
k^{1/4}\le C\,\beta^{-6}\log(2/\beta)
                 \log^2(2sk)\log(2sk/\beta).
\tag{A13}
$$

This has the full finite dependence of Theorem 1.1 of the note [IP](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000146-inner-product-depth-two-threshold/tex/intro.tex#L5-L19). The rank calculation is what permits arbitrary functions in Step 14.

**Explicit sizes.** Put $T=2sk\ge4$ and let $0<\beta\le1/2$. Since $k+2\le2k$, we have $q\le8sk/\beta$, $R\le17s^2k^2/\beta$ and

$$
B\le3+(s+1)\log T\le T^2,\qquad
 \log(2R/\beta)\le4\log(T/\beta).
$$

For the first bound use $s!\le s^s$, $s\le T/4$ and $\log T\le T/2$. On a correct Boolean input the signed integer score has magnitude at least one, so adding 1 after doubling preserves its sign. Collisions cost only the union bound in Step 16. Where $H_k=-1$ the probability of a positive entry is at most $1-(1/2+\beta/2)$, because no entry is zero. Substitution in [(A11)](#eq-A11) gives [(A13)](#eq-A13) with $C=16/c$.

## 10.7. Parameters and conclusion

<a id="step-19"></a>

**19.** Steps 6 to 18 give a finite implication. For any permitted $k,t$ with $W\le t^2/64$ and $\alpha>\epsilon$, inequality [(A13)](#eq-A13) holds with $s=W+1$, $\beta=\alpha-\epsilon$, by monotonicity. If $\alpha<m^{-1/48}$, the second term of [(A1)](#eq-A1) is at most $m$, so Step 2 suffices. Otherwise put $L=\log m$, $M=\log(2/\alpha)$. For $k\le m$, $s\le m^2+1$, $\beta\ge\alpha/2$, [(A13)](#eq-A13) implies

<a id="eq-A14"></a>

$$
k\le C_1\alpha^{-24} M^4 L^{12}
\tag{A14}
$$

with $C_1$ depending only on $c$. Indeed $\log(2/\beta)\le M+1$, the other two logarithms are $O(L)$, and we raise the bound to the fourth power. Explicitly, for $m\ge4$ and $m^{-1/48}\le\alpha\le1/2$,

$$
\log T\le5L,\qquad\log(T/\beta)\le7L,\qquad
 \log(2/\beta)\le3M/2,\qquad \beta^{-6}\le64\alpha^{-6},
$$

so [(A14)](#eq-A14) holds with $C_1=(268800/c)^4$, since $16\cdot64\cdot\tfrac32\cdot25\cdot7=268800$.

<a id="step-20"></a>

**20.** Fix $K>C_1+1$. Choose $k$ to be the least even integer at least $K\alpha^{-24} M^4 L^{12}$, and $t=8\lfloor m/(80k)\rfloor$. Write $A_*=\alpha^{-24}M^4L^{12}$ and $D_*=K+2$, and take $m$ so large that

$$
\sqrt m\ \ge\ 2560\, D_*\, L^{17}.
$$

This holds for all sufficiently large $m$, independently of $\alpha$. Since $M\le L$, the even ceiling satisfies

$$
K A_*\le k<K A_*+2\le D_* A_*\le D_*\sqrt m\,L^{16}.
$$

Now $m/(80k)\ge32 L$, so $t$ lies between $m/(20k)$ and $m/(10k)$. In particular $t\ge128L$, $k\le m\le2^{t/8}$, Step 6 applies, and

$$
\epsilon\le m^{-2}+(m+1)m^{-32}\le2m^{-2}\le\alpha/2.
$$

If $W\le t^2/64$, the top size parameter is at most $m^2+1$, the hypotheses of Step 19 hold, and [(A14)](#eq-A14) contradicts the choice of $k$ because $K>C_1$. Consequently $W>t^2/64\ge m^2/(25600 k^2)$. With $c_0=1/(25600 D_*^2)$ and Step 2 in both regimes this proves [(A1)](#eq-A1). Equality at $\alpha=m^{-1/48}$ is allowed in the second regime. Take $m_0\ge4$ such that the displayed condition on $\sqrt m$ holds for all $m\ge m_0$. It depends only on $c$. No finite computation is used to infer it.

<a id="step-21"></a>

**21.** For $\alpha=m^{-1/144}$, which is at most $1/2$ once $m\ge2^{144}$, [(A1)](#eq-A1) gives

$$
W=\Omega(m^{5/3}/\log^{32} m),\qquad
W=\Omega_\delta(m^{5/3-\delta})
$$

for every fixed $\delta>0$, since $48/144=1/3$ and $M=1+(\log m)/144$ costs eight further powers of $\log m$. If advantage means absolute sign correlation, first orient the output and use $\alpha=m^{-1/144}/2$. This changes only constants. At constant positive advantage the denominator in [(A1)](#eq-A1) costs $\log^{24}m$. This is a statement at depth at most three. It entails no class separation.

## 10.8. Dependencies and finite checks

| Steps | Depends on | Hand check |
|---|---|---|
| 1–2 | Model and balance | Right multiplication by $H$ pairs the 60 products with opposite labels. Score zero forbids simple sign reversal. |
| 3–4 | Finite group cancellation, Step 2 | At two letters the one internal mask gives 60 words. The left mask multiplies this by 60. One coded bit with two possible values is a literal or a constant. |
| 5–6 | Two conjugations in $A_4\subset A_5$ | $B^{-1}(13)(24)B=(23)(14)$. At $a=0,b=1$, using $B$ twice would leave $B^2$. |
| 7 | 3–6 and disjoint intervals | Concentrating all reads on the first slot leaves a zero-cost alternative. Equal slot costs give the average exactly. |
| 8 | 2 and 7 | One $y$ bit can yield three functions, constant 0, a literal and constant 1. It can require two comparisons. |
| 9–10 | 8 and the rectangle property | For $a\in\{0,0,0,1\}$, $b=0$, equality with the median certifies true. Reversing that tie would certify a wrong answer. |
| 11–12 | 6, good rectangles from 10 | One fair bit pair has product 1 with probability $1/4$. For $t$ pairs the signed mean is $2^{-t}$. [(A9)](#eq-A9) budgets bias. |
| 13–14 | 4, 7–12, depth bound | Choosing a row after seeing $y$ could turn an arbitrary answer into a one-sided bit. Maximization is over average success for all columns. |
| 15–16 | Imported theorem, 14 | Equality needs its own term. Distinct ranks can collide with probability $1/q$ for each hash. |
| 17–18 | 2, 15–16 | For $x=y=0$, $a=b=e_1$, omitting $a\cdot b$ gives the wrong sign. An odd integer cannot vanish on a collision. |
| 19–21 | 2, 6, 10, 12–14, 18 | The largest chosen $k$ is $O_K(\sqrt m\log^{16}m)$. The powers 6, 4 and 2 multiply to 48. |

The accompanying programs check the sampling identity [(A2)](#eq-A2)–[(A3)](#eq-A3) exhaustively for $m=1,2$ and on 18 control strings for $m=3$, the averaging of Step 4, the words of Steps 5 and 6, the case $m=1$ of Step 2, and finite instances of the inequalities and identities in Steps 8 to 21. No finite check is an input to [(A1)](#eq-A1).

The programs are described in the [checks README](../checks/README.md#uniform-a5-words).

## References for Section 10

- Claude. [*Inner Product Is Hard for Depth-Two Threshold Circuits*](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000146-inner-product-depth-two-threshold/tex/threshold.tex#L5-L10). Note 000146, December 2026. Section 10, Theorem 10.1 [SR]. Theorem 1.1, p. 2 [IP](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000146-inner-product-depth-two-threshold/tex/intro.tex#L5-L19). Revision `a9d52cd52f439085d5bcb306a8c318cd258878e9`.
- Alman and Williams. [arXiv:1611.05558v2](https://arxiv.org/pdf/1611.05558v2#page=17), Appendix D, Theorem D.1 [AW].
- Pascal Tesson and Denis Thérien. [*Bridges between Algebraic Automata Theory and Complexity Theory*](https://www.uni-ulm.de/fileadmin/website_uni_ulm/iui.inst.190/Mitarbeiter/toran/beatcs/column88.pdf). Bulletin of the EATCS 88, 37–64, 2006. Proof sketch of Theorem 8 [TT].
- Werby. [Hexagon preprint 2612.02955v3](https://hexagonmath.org/pdf/2612.02955v3), on adaptive comparison trees and inner product. Theorem 1.1 and Section 2 [We].
