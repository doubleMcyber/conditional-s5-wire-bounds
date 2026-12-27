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

<a id="version-020-section-10"></a>

## Version 0.2.0, Section 10

Version 0.2.0 adds the distributional theorem of [Section 10](UNIFORM.md). The entries above are unchanged and refer to Sections 1 to 9. Section 10 renumbers the reviewed displays (1) to (14) as (A1) to (A14), so that its tags cannot be confused with those of the exact theorems. Apart from the tags, the fourteen tagged formula bodies are unchanged. The added displays are the quotation of the imported theorem, three displays of the referee's conditioning audit, and five displays of the referee's explicit sizes and uniform cutoff.

### Source key for Section 10

- P2 denotes the 359-line reviewed `PROOF.md` of the distributional theorem, SHA-256 `b9ad230dae63361a5b374049c418efbe91e534c357913ebaa940b173e957fc1d`.
- V2 denotes the independent referee's `VERDICT.md` for that proof, SHA-256 `a8be8bcc6963ae32cff93d4ca97bea35d9e94ec916428dd9f7f308f796ae6345`.
- R2 denotes the referee's `RESULT.md`, SHA-256 `6bcbc5071803c14f887f45538b6ad707a2e8e4b3af0bf10bb12148bcc17f9348`.
- N2 denotes [note 000146, threshold.tex lines 5 to 10](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000146-inner-product-depth-two-threshold/tex/threshold.tex#L5-L10), label `inner-product-depth-two-threshold:thm:sign`, revision `a9d52cd52f439085d5bcb306a8c318cd258878e9`. It is Theorem 10.1 of the note.

### Display locations and changes

Page numbers refer to the accompanying PDF. The paired line ranges refer to [UNIFORM.md](UNIFORM.md) and [report.tex](../report/report.tex), in that order, from the opening to the closing delimiter. P2 and V2 give the source lines. In V2 the step ledger row for step $n$ is line $14+n$.

| Item | Page | UNIFORM / TeX lines | P2 lines | V2 lines | Dependency or change |
|---|---:|---|---|---|---|
| [(A1)](UNIFORM.md#eq-A1) | 14 | 17–21 / 527–530 | 25–28, tag (1) | 7, 15 | Body unchanged. P2 says $c_0$ is absolute. Here $c_0$ and $m_0$ depend only on the constant $c$ of the imported theorem, which V2 line 15 states. The remark on $\eta(\delta)$ (P2 29) is dropped, since V2 line 15 reads it only as the corollary of Step 21. The linear term is stated for $m\ge2$ (V2 7). |
| [Step 2](UNIFORM.md#step-2), case $m=1$ | 14 | 31 / 539 | 32–43 | 7, 16, 63 | Added paragraph. The ranks and the count 34/60 are those of V2 line 63. |
| [(A2)](UNIFORM.md#eq-A2) | 15 | 41–44 / 545–547 | 49–51, tag (2) | 17 | Unchanged. |
| [(A3)](UNIFORM.md#eq-A3) | 15 | 50–53 / 549–551 | 56–58, tag (3) | 17 | Unchanged. |
| [Step 4](UNIFORM.md#step-4) | 15 | 59 / 555 | 61–70 | 18 | The phase assumes an unmasked product $H^z$. As V2 explains, at a receiver each input bit with values $b_0,b_1$ becomes $b_0+(b_1-b_0)w$. |
| [(A4)](UNIFORM.md#eq-A4) | 15 | 69–72 / 561–563 | 77–79, tag (4) | 19 | Unchanged. |
| [(A5)](UNIFORM.md#eq-A5) | 15 | 82–86 / 568–571 | 89–92, tag (5) | 20 | Unchanged. |
| [Step 8](UNIFORM.md#step-8), bottom gate | 16 | 100–102 / 581–583 | 118–120 | 22 | Unchanged, untagged. |
| [(A6)](UNIFORM.md#eq-A6) | 16 | 108–111 / 585–587 | 127–129, tag (6) | 22 | Unchanged. |
| [(A7)](UNIFORM.md#eq-A7) | 16 | 128–131 / 600–602 | 158–160, tag (7) | 24 | Unchanged. |
| [(A8)](UNIFORM.md#eq-A8) | 17 | 143–147 / 609–612 | 178–181, tag (8) | 25 | Unchanged. |
| [(A9)](UNIFORM.md#eq-A9) | 17 | 157–162 / 617–621 | 187–191, tag (9) | 26 | Unchanged. |
| [(A10)](UNIFORM.md#eq-A10) | 17 | 172–175 / 626–628 | 208–210, tag (10) | 27 | Unchanged. |
| Order of the choices, first display | 17 | 181–183 / 633–635 | none | 39–44 | Added from the referee's conditioning audit. The referee's $D$ is written $D_0$, since $D$ is the involution of Step 5, and "leaf" is written "transcript". |
| Order of the choices, second display | 17 | 187–190 / 637–640 | none | 45–49 | Added from the audit. Unchanged apart from the macro for $\mathrm{IP}$. |
| Order of the choices, third display | 17 | 194–196 / 642–644 | none | 50–55 | Added from the audit. Unchanged apart from macros. |
| [Imported theorem](UNIFORM.md#eq-sr) | 18 | 212–216 / 655–661 | 230–237 | 29, 67–70 | Added verbatim quotation of N2. P2 line 230 cites `Statements.lean` lines 106 to 115 at the pinned revision. At that revision the Lean statement is at lines 120 to 130. The citation here is the TeX statement N2, which V2 line 67 checked. |
| [(A11)](UNIFORM.md#eq-A11) | 18 | 226–229 / 667–670 | 238–241, tag (11) | 29, 67–70 | Body unchanged. The text now says the display is the quoted theorem with $n=k$ and integral $R$, and that $B$ here is not the three-cycle of Step 5. |
| [Step 17](UNIFORM.md#step-17), integer weights | 19 | 241–243 / 678–680 | 264–266 | 31 | Unchanged. |
| Step 17, $R$ and $B$ | 19 | 249–252 / 684–687 | 280–283 | 31 | Unchanged. |
| [(A12)](UNIFORM.md#eq-A12) | 19 | 262–266 / 692–695 | 289–292, tag (12) | 32 | Unchanged. |
| [(A13)](UNIFORM.md#eq-A13) | 19 | 272–276 / 697–700 | 299–302, tag (13) | 32, 71, 78 | Unchanged. The inline link to Theorem 1.1 of the note is the reference [IP]. |
| Explicit sizes | 19 | 282–285 / 705–708 | none | 73–78 | Added from V2. The paragraph also records $C=16/c$ (V2 78). |
| [(A14)](UNIFORM.md#eq-A14) | 19 | 297–300 / 715–717 | 314–316, tag (14) | 33, 89 | Body unchanged. "$C_1$ absolute" (P2 317) is written "$C_1$ depending only on $c$". |
| Step 19, logarithms | 19 | 304–307 / 719–722 | none | 84–89 | Added from V2. The product $16\cdot64\cdot\tfrac32\cdot25\cdot7=268800$ is spelled out from $C=16/c$ and the four bounds of the display. |
| [Step 20](UNIFORM.md#step-20), cutoff | 20 | 315–317 / 727–729 | 320–329 | 34, 89–92 | Added from V2 with $D_*=K+2$. P2 asks only for sufficiently large $m$. |
| Step 20, choice of $k$ | 20 | 321–323 / 731–733 | 320–329 | 93–96 | Added from V2. |
| Step 20, error | 20 | 327–329 / 735–737 | 320–329 | 97–101 | Added from V2. The constant $c_0=1/(25600D_*^2)$ is from V2 line 101. |
| [Step 21](UNIFORM.md#step-21) | 20 | 337–340 / 742–745 | 332–335 | 35 | Unchanged. The text adds that $\alpha\le1/2$ once $m\ge2^{144}$ and that $M$ costs eight powers of $\log m$, from V2 line 35. |

### Between displays in Section 10

- P2 1–14 is the private framing of the draft. It is replaced by the opening paragraph of Section 10 and the scope paragraph after the theorem, which keep the distributional statement separate from the exact theorems.
- The step texts follow P2 18–340 in order, with the run-in step numbers 1 to 21 kept. References to "the note's §10.3 reduction" and to Alman and Williams use the reference list. The Alman and Williams link cites arXiv version 2.
- The [dependency table](UNIFORM.md#108-dependencies-and-finite-checks) (p. 21, UNIFORM.md 346–358, report.tex 753–769) is P2 342–356 with "External matrix theorem" written "Imported theorem". P2 358–359 point to the draft's own check files and are replaced by a sentence on the programs in [checks](../checks/README.md#uniform-a5-words).
- V2 57–61 lists three finite adversaries and R2 summarizes the referee's replay. They are not premises of (A1) and are not reproduced. The two added programs use only the Python standard library.
- README.md 67–69 restates (A1). PRIORART.md 111–113 gives the comparison in the referee's prior-work discussion, lines 35–39.
