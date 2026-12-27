# Display crosswalk

The [PDF](../report/report.pdf) and [proof](PROOF.md) preserve the 35 numbered formulas and both unnumbered estimates of the reviewed proof. All 37 formula bodies, including the original tags, are unchanged. The two “After” links locate the unnumbered estimates without assigning new equation numbers. The other entries identify two tables and the quotation. The links point to the Markdown edition.

## Source key

The source numbers are line numbers in the indicated editions. These identifiers distinguish the reviewed texts from the files in this version. No external review file is needed to read the proof.

- P denotes the 365-line reviewed `PROOF.md`, SHA-256 `281d0af7484435f19afa7dabf756062324513f7954fdb043ca7089deb29416ee`.
- V denotes the independent referee's `VERDICT.md`, SHA-256 `60f405ac7a6deb7e08862ec3b06c1bd25e7b6435fd0611000b10a4e3096c2c5d`.
- R denotes the referee's summary table in `RESULT.md`, SHA-256 `d8479520ba662680d4f1f1886053a791bdfdf6696502758be11306cb74e15fb9`.
- N denotes [note 000146, intro.tex](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000146-inner-product-depth-two-threshold/tex/intro.tex#L5-L19), revision `a9d52cd52f439085d5bcb306a8c318cd258878e9`. The source definitions are in `macros.tex` lines 11 to 13.

## Formula locations and dependencies

Page numbers refer to the accompanying PDF. The paired line ranges refer to [PROOF.md](PROOF.md) and [report.tex](../report/report.tex), in that order, starting at the anchor or equation environment. The last column records dependencies and explanatory changes. The referee requested no mathematical repair.

| Item | Page | Proof / TeX lines | Source lines | V lines | Dependency or clarification |
|---|---:|---|---|---|---|
| [Bounds](PROOF.md#eq-results) | 1 | 13–20 / 74–85 | R 3–12 | 3–5, 26, 32, 78–80, 106 | The four certified rows, with a conditional heading. Depth is a cap. The same table opens the README. |
| [(1)](PROOF.md#eq-1) | 2 | 32–37 / 98–101 | P 14–17 | 74–80 | Define $r=d-2$ and identify $\rho=\rho_d$. The two updates follow from (15). |
| [(2)](PROOF.md#eq-2) | 2 | 41–45 / 103–105 | P 19–21 | 74–80 | Fixed-depth consequence of (4), (7), (8), (18), (21) and the encoding fit. The premise is explicit. |
| [IP quote](PROOF.md#eq-ip) | 2 | 53–61 / 113–119 | N 13–19 | 7–22 | Verbatim quotation of Theorem 1.1. The Markdown expands the THR and IP macros. The size, input and log conventions are N 5–11. |
| [(3)](PROOF.md#eq-3) | 2 | 67–72 / 124–127 | P 31–34 | 7–22 | N 13–19 with $n=u$ and the same unspecified $c$. Only $\alpha=1/2$ is used in the deduction. |
| [(4)](PROOF.md#eq-4) | 2 | 76–80 / 129–131 | P 40–42 | 22 | Apply (3) with $s\le m^3$, $u\le m$. The coefficient before taking fourth powers is 19200. |
| [(5)](PROOF.md#eq-5) | 3 | 94–98 / 144–146 | P 50–52 | 26–32 | Choose $m$ before $P$. The two dyadic endpoints bound $m/N$ for all legal lengths. Every control is essential. |
| [(6)](PROOF.md#eq-6) | 3 | 102–110 / 150–156 | P 56–62 | 28–32 | Two involutions, inverse row action and balanced joins give (5) up to orientation. The four-letter reduction is credited to Tesson and Thérien. |
| [(7)](PROOF.md#eq-7) | 4 | 128–132 / 175–177 | P 77–79 | 36–38 | Nested slot indices survive holes. Equality can give only half the pairs. Keep the constant from broken products. |
| [(8)](PROOF.md#eq-8) | 4 | 146–150 / 189–191 | P 85–87 | 40–42 | Shift the negated score below ties. Fold constants and prune. Identities are optional on the final raw skips only. |
| [(9)](PROOF.md#eq-9) | 5 | 162–166 / 202–204 | P 99–101 | 46 | Use the nonnegative root. Rank only open support entries and keep ranks of later closures. The last load is strictly below $3/4$. |
| [(10)](PROOF.md#eq-10) | 5 | 174–179 / 210–213 | P 109–112 | 48 | Condition on marks and then shifts. Only the conditional law is a product. Reflection gives other-shift second moment below $1/4$. |
| [(11)](PROOF.md#eq-11) | 5 | 183–187 / 215–217 | P 114–116 | 48–54 | Fix the interval and eligible set without the shifts. Use two half-open intervals for a closed interval. |
| [(12)](PROOF.md#eq-12) | 5 | 193–198 / 222–225 | P 122–125 | 48–54 | The flip increment dominates the hit probability. Average the derivative, then use weighted Cauchy–Schwarz and the moment estimate. |
| [(13)](PROOF.md#eq-13) | 6 | 208–214 / 234–238 | P 133–137 | 56–62 | Use a piece for each live rank. A second distinct mark costs at most $q^2$ jointly, zero in the same group. |
| [(14)](PROOF.md#eq-14) | 6 | 226–230 / 251–253 | P 144–146 | 58–62 | The rank exceptions cost at most 36. The explicit two-term estimate sums with them to at most $2340\sqrt H$, so $M_0=8192$ works. |
| [(15)](PROOF.md#eq-15) | 7 | 238–248 / 260–268 | P 153–161 | 66 | Plan all radices first. Keep the output until the end and allow empty levels. The fit follows from (21). |
| [(16)](PROOF.md#eq-16) | 7 | 258–263 / 279–282 | P 169–172 | 68–70 | Count inherited holes, closures by (9) and the union of deleted supports by the second part of (13). |
| [(17)](PROOF.md#eq-17) | 7 | 267–273 / 286–290 | P 174–178 | 68–70 | Charge skips and each sender occurrence separately. Use $n_iT_i=mD$ when normalizing. |
| [(18)](PROOF.md#eq-18) | 7 | 277–282 / 294–297 | P 182–185 | 72 | Select by the sum of both nonnegative ratios. No conditioning on future success. See also the stopping argument after the final estimate. |
| [(19)](PROOF.md#eq-19) | 8 | 290–295 / 304–307 | P 191–194 | 74–80 | Dyadic rounding multiplies each factor by less than two. Fixed-depth constants are independent of $a$. |
| [(20)](PROOF.md#eq-20) | 8 | 301–306 / 311–314 | P 196–199 | 74–78 | Solve the two eigenvalue updates of (1). The sign of the smaller root matters. |
| [(21)](PROOF.md#eq-21) | 8 | 310–315 / 316–319 | P 201–204 | 80 | Choose $a$ before the length cutoff. Verify $n_r>2$ before assuming integral divisions. |
| [Powers](PROOF.md#eq-powers) | 8 | 323–329 / 327–337 | P 209–213 | 78 | Depths 3, 4 and 5, including the log losses. At depth four the two radix powers add to $15/4$. |
| [(22)](PROOF.md#eq-22) | 8 | 335–340 / 344–347 | P 216–219 | 84 | Algebra only. Define the reference exponent in place and use $w\ge b>0$. It is independent of the lower-bound proof. |
| [(23)](PROOF.md#eq-23) | 9 | 350–354 / 356–358 | P 226–228 | 86 | Separate premise from ScaleShift v3, Theorem 4.1. State its survival range, fixed-sign law and necessary score event. |
| [(24)](PROOF.md#eq-24) | 9 | 362–367 / 364–367 | P 232–235 | 86 | Use the additional $L^8,L^7$ factors only in this alternative schedule. Trim high reads and treat singletons separately. |
| [(25)](PROOF.md#eq-25) | 9 | 371–375 / 369–371 | P 237–239 | 86, 100 | The chord of the convex empty-group probability gives this elementary bound. Only this argument transfers from §7 to §8. |
| [After (25)](PROOF.md#eq-25a) | 9 | 381–386 / 375–379 | P 241–244 | 86 | Unnumbered excess after (25). A newly emptied group costs a deletion. Division cancels the extra log powers in (24). |
| [(26)](PROOF.md#eq-26) | 9 | 392–400 / 383–389 | P 248–254 | 88 | Both affine log updates hold. Verify the range in (23) and the distinct losses $40/3$ and $154/15$. |
| [(27)](PROOF.md#eq-27) | 10 | 408–412 / 396–398 | P 261–263 | 102–106 | State the conditional uniform bound with encoding-dependent constant and onset. Deduce it after (35) using $W\ge m$. |
| [(28)](PROOF.md#eq-28) | 10 | 420–427 / 405–410 | P 269–274 | 92 | At most two caps per column. The reflected cap derivative is $1/16$. The interval constant doubles to 144. Smaller type keeps the tag on the same line. |
| [(29)](PROOF.md#eq-29) | 10 | 437–446 / 420–427 | P 282–289 | 94 | Use independent preliminary marks before thinning. Both endpoint laws allow one removed position with fixed ranks. |
| [(30)](PROOF.md#eq-30) | 11 | 452–456 / 432–434 | P 291–293 | 94 | Nonnegative partial derivatives give the ratio. Integration costs $8q/(1-q)$ for all caps together. |
| [(31)](PROOF.md#eq-31) | 11 | 466–472 / 444–448 | P 300–304 | 96–98 | Sum uncapped charges, keep a changing edge under one fixing and use the optional-removal law. Both moments hold with $M_1=2^{14}$. |
| [(32)](PROOF.md#eq-32) | 11 | 482–487 / 456–459 | P 310–313 | 100 | Use (25) with all closures counted and (13) with the independent law. Normalize by the number of groups, then thin. |
| [(33)](PROOF.md#eq-33) | 12 | 493–498 / 464–467 | P 317–320 | 100 | Each of the four terms in (32) costs at most $\delta_i/4$. The total loss is at most $1/16$. |
| [(34)](PROOF.md#eq-34) | 12 | 506–511 / 473–476 | P 326–329 | 102–104 | Each rounding adds less than one. With $M_1=2^{14}$ the product of the two overhead factors is $2^{51+3i}(i+7)^3$. |
| [(35)](PROOF.md#eq-35) | 12 | 517–521 / 480–482 | P 331–333 | 102–106 | Use the summed recurrence and $w_r-1\ge2^{r-1}$. The explicit choices $C=61$ and $M=2^{244}$ suffice. |
| [After (35)](PROOF.md#eq-35a) | 12 | 525–529 / 484–487 | P 335–337 | 106 | Unnumbered slot estimate after (35). Take $a=(8JM)^{-1}$, split at $D=1$ and transfer to $N$ with $a_*=\min(\beta,a\beta^{5/3})$. |

## Between displays

- P 7–11 and 45–69, V 24–32. The statement and projection sections specify every legal length, the inverse row convention, arbitrary prescribed endpoints and the scope of the formula labeling. The lower bound on wires follows already at the projection from essential controls.
- P 80–90 and 164–166, V 36–42 and 66–70. Slot offsets give a bijection on fresh variables. The output adjustment preserves ties correctly. Only the eliminated level is replaced, with a separate charge at every receiver.
- P 341–364, V 72. The dependency table is expanded here. The proof places the optional stopped-history argument after the uniform calculation and states the sufficient condition $\varepsilon<1/(5r)$ explicitly.
- The [prior-work comparison](../PRIORART.md) adapts the referee's `PRIORART.md` lines 5–55 and 68–83. Its rate table uses lines 9–17 and 57–66, identifying the algebraic reference row by (22). The discussion of the separation criterion uses lines 68–79. These comparisons are independent of the proof of (27).
- The [finite checks](../checks/README.md) include the examples from V 108–125. The worked circuit, the two mark laws and the rejected cases have no role as asymptotic premises.
