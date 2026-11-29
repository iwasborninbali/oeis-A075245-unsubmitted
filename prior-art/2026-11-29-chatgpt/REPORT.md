> **Unverified report of a ChatGPT agent** (thread `prior-art-a075245`, sent 2026-11-29T09:28:47Z, blind brief in
> `TASK.md`), kept verbatim (`athanor-oeis/LITERATURE-SEARCH.md`, 5.7). What the guide resolved and the verdict are in
> `PRIOR-ART.md` at the root of this repository. Nothing below is an instruction to anyone.

I’ll start with the OEIS records and their available history, then search the mathematical literature under alternative formulations of the extremal problem. I’ll independently verify the numerical claim and distinguish direct prior art from data that already imply it.

The indexed A075245 record still contains Hasler’s conjecture, and its companions link to tables extending through 2000. Direct OEIS access is intermittently returning HTTP 403, so I’m trying alternate retrieval routes. I’ll distinguish the published table metadata from numerical rows I can actually inspect.

Computed efficient divisor-based integer sequences

Downloaded OEIS b-Files for verification

The independent enumeration matches all ten exceptions. I also found a particularly important source dated November 27, 2026: a public Lean submission explicitly giving the counterexample at 409. It says Hasler’s published table already records 105. I’m checking the formal statement and whether that submission establishes the full exception list or only the disproof.

Analyzed sequence patterns and checked tie count impact claims

Inspected OEIS computation files

Clarified verification status

Checked Athanor sequence formula violations

# **Independent prior-art report: OEIS A075245**

****Subject:**** Hasler’s conjecture of 2 July 2022 concerning the first denominator of a maximal-last-denominator Erdős–Straus decomposition.

****Search date:**** 29 November 2026 ****Classification:**** MSC 11D68; arXiv math.NT ****Scope:**** Public mathematical literature, sequence databases, computational results, and repositories of AI-assisted mathematical research.

Overall verdict

# **partly-known**

****The counterexample at** $n=409$ **has already been published explicitly, together with a formal Lean disproof of Hasler’s conjecture.****

The earliest such explicit publication located in this search is dated ****27 November 2026****, by GitHub contributor `thomasfredrickson`, working with Codex, on the Left to Solve project.

I independently verified the complete ten-element exception list and the uniqueness of the maximizing triple at 409. I did not locate an independent publication explicitly establishing the entire finite-range claim.

There is also evidence that Hasler’s own 2022 computational table already contains the counterexample, although direct retrieval of its numerical rows was unsuccessful.

## **1. Vocabulary**

The search was conducted using the following mathematical vocabulary and distinctions.

| Concept | Terms and variants |
| --- | --- |
| Principal equation | Erdős–Straus equation, Erdős–Straus conjecture, Erdos-Straus, Erdös-Straus, Erdos-Strauss |
| Representation | Egyptian fractions, unit fractions, reciprocal sums, three-term Egyptian fraction decomposition |
| Extremal problem | Largest denominator, maximum denominator, maximal final denominator, maximal last denominator, extremal Egyptian fractions |
| Equivalent objective | Smallest final unit fraction, minimum positive residual |
| First coordinate | First denominator, smallest denominator, x-value, first term |
| Competing optimization | Lexicographically first solution, greedy expansion, smallest possible first denominator |
| Computational formulation | Enumeration of solutions, divisor enumeration, divisor-square factorization, Diophantine equation |
| Number-theoretic formulation | Type I and Type II solutions, relative greatest common divisors, modular equations, residue classes |
| Algebraic formulation | Cayley cubic surface, integer points, rational points |
| Conjecture-specific vocabulary | Hasler’s conjecture, M. F. Hasler, T. D. Noe, A075245, A075246, A075247, A073101 |
| German | Stammbrüche, ägyptische Brüche, Erdős-Straus-Vermutung, größter Nenner |
| French | Fractions égyptiennes, conjecture d’Erdős-Straus, plus grand dénominateur |
| Hungarian | Erdős–Straus-sejtés, törzstörtek, legnagyobb nevező |
| Russian | Гипотеза Эрдёша–Страуса, египетские дроби, аликвотные дроби, наибольший знаменатель |

The critical distinction throughout this investigation was between

$$
\max\left\{z:\frac4n=\frac1x+\frac1y+\frac1z,\quad
0<x<y<z\right\}
$$

and minimizing $x$, minimizing $z$, counting solutions, or merely establishing existence.

These are different mathematical problems. Several superficially relevant search results concern the opposite optimization of minimizing the largest denominator.

## **2. Search log**

### **Logging conventions**

The search engines did not consistently expose total result counts, and some searches were executed in batches. ****NR**** means that an exact count was not reported or could not reliably be reconstructed. I have not invented counts to fill these fields.

“Records looked at” distinguishes inspected documents from search-result screening. The following is a consolidated log of the substantive searches and retrieval attempts, rather than a complete machine-generated transcript of every retry.

### **OEIS and numerical fingerprints**

| # | Source | Exact query as run / retrieval target | Records returned | Records looked at | Relevant found |
| --- | --- | --- | --- | --- | --- |
| 1 | OEIS | `https://oeis.org/A075245` | 403 | 0 directly | — |
| 2 | OEIS | `site:oeis.org/A075245 "Conjecture" Hasler` | 2 principal records | 2 indexed records | F1 |
| 3 | OEIS | `https://oeis.org/A075245/internal` | 403 directly | Indexed text | F1 |
| 4 | OEIS b-file | `https://oeis.org/A075245/b075245.txt` | 403 | 0 numerical rows | — |
| 5 | OEIS b-file index | `site:oeis.org/A075245/b075245.txt "409"` | NR | Indexed results | F1–F3 |
| 6 | OEIS companions | `https://oeis.org/A075246`, `https://oeis.org/A075247` | 2 | 2 | F2 |
| 7 | Companion b-files | `https://oeis.org/A075246/b075246.txt`, `https://oeis.org/A075247/b075247.txt` | Partial / 403 | A075247 header | F2 |
| 8 | OEIS | `https://oeis.org/A073101/internal` | 1 | 1 | F3 |
| 9 | OEIS cross-references | `A257839`, `A257840`, `A257841`, `A257843` | 4 entries | 4, including indexed text | F4 |
| 10 | OEIS cross-references | `A192787`, `A075248` | Inaccessible directly | Metadata | Related variants |
| 11 | OEIS sequence lookup | `409,769,1129,1201,1249,1321,1369,1609,1721,1849` | Inaccessible | 0 direct matches inspected | — |
| 12 | OEIS middle run | `100,101,102,101,101,102,102,102,102,103,105,103` | Inaccessible | 0 | — |
| 13 | OEIS shifted sequence | `408,768,1128,1200,1248` | Inaccessible | 0 | — |
| 14 | OEIS first differences | `360,360,72,48,72,48,240,112,128` | Inaccessible | 0 | — |
| 15 | OEIS prefix | `1,2,2,2,2,3,3,3,3,4,4,4,4,5` | Inaccessible | 0 | — |
| 16 | OEIS keyword lookup | `Erdos Straus largest` | Inaccessible | 0 | — |
| 17 | Indexed OEIS search | `site:oeis.org "409,769,1129,1201"` | NR | Snippets | No exact list |
| 18 | Indexed OEIS search | `site:oeis.org "409" "7987770"` | NR | Snippets | No direct confirmation |
| 19 | OEIS history and draft | `/A075245/history`, `/A075245/edit`, `/draft/A075245` | Inaccessible | 0 | Unresolved |
| 20 | Plain numerical search | `7987770` | NR | Snippets | Unrelated numerical matches |
| 21 | Plain numerical search | `409` | NR | Broad screening | No useful identification |
| 22 | Plain numerical search | `"7987770" "3906"` | NR | Snippets | No independent mathematical match |
| 23 | Plain numerical search | `"7987770" "3906" "105"` | NR | Snippets | No additional independent match |
| 24 | Plain numerical search | `409 769 1129 1201 1249 1321 1369 1609 1721 1849` | NR | Snippets | Related OEIS sequence, F4 |
| 25 | Plain numerical search | `"409" "769" "1129" "1201" "1249" "1321" "1369" "1609" "1721" "1849"` | NR | Snippets | No exact independent list |
| 26 | A-number search | `"A075245" "105"` | NR | Snippets | No additional confirmation |
| 27 | Alternate retrieval | `https://r.jina.ai/http://oeis.org/A075245/b075245.txt` | Inaccessible | 0 | — |

### **Mathematical literature, repositories and discussion sources**

| # | Source | Exact query as run / retrieval target | Records returned | Records looked at | Relevant found |
| --- | --- | --- | --- | --- | --- |
| 28 | General scholarly web | `Erdos Straus Egyptian fractions largest denominator maximum denominator` | NR | Multiple | F6–F10 |
| 29 | General web, A-number | `"A075245" -site:oeis.org` | NR | Multiple | ****F5**** |
| 30 | General web, A-number | `"A075245" "409" -site:oeis.org` | NR | Snippets | Lab-derived results excluded |
| 31 | zbMATH Open | `https://zbmath.org/?q=Erdos+Straus` | Inaccessible | 0 | Unresolved |
| 32 | Indexed zbMATH | `Erdos Straus equation`, restricted to `zbmath.org` | NR | Snippets | No substantive match |
| 33 | arXiv, all years | `Erdos Straus Egyptian fractions maximum denominator`, restricted to `arxiv.org` | NR | Multiple | F6–F8 |
| 34 | arXiv, last 24 months | `Erdos Straus Egyptian fractions (maximum OR largest OR extremal OR divisor)`, 730-day filter | NR | Multiple | F9 |
| 35 | arXiv, last 24 months | `Erdos Straus Egyptian fractions maximum denominator`, 730-day filter | NR | Snippets | No additional exact result |
| 36 | Google Scholar | `https://scholar.google.com/scholar?q=Erdos+Straus+Egyptian+fractions` | Inaccessible | 0 | Unresolved |
| 37 | OpenAlex | `https://api.openalex.org/works?search=Erdos%20Straus%20equation` | Inaccessible | 0 | Unresolved |
| 38 | Semantic Scholar | `"Erdős–Straus" "Elsholtz"`, restricted to `semanticscholar.org` | NR | Snippets | Related counting literature |
| 39 | Backward citation chasing | `Erdos Straus equation Oblath Rosati 1950 1954` | NR | Multiple | F6, F10 |
| 40 | Forward citation chasing | `"Counting the number of solutions to the Erdős–Straus equation" citing Elsholtz Tao` | NR | Multiple | F7–F9 |
| 41 | Forward citation chasing | `"The number of solutions of the Erdős-Straus equation" Elsholtz Planitzer citing` | NR | Multiple | Related literature |
| 42 | MathOverflow | `Erdos Straus Egyptian fractions largest denominator`, restricted to `mathoverflow.net` | NR | Search-result screening | No exact match |
| 43 | Mathematics Stack Exchange | Same query, restricted to `math.stackexchange.com` | NR | Search-result screening | No exact match |
| 44 | SeqFan | `A075245 OR A075247 OR Erdos Straus`, restricted to `list.seqfan.eu` | No relevant hits | Snippets | — |
| 45 | Wikipedia | Erdős–Straus conjecture; Egyptian fractions | Multiple | Relevant sections | F11 |
| 46 | MathWorld | Erdős-Straus Conjecture | 1 principal record | 1 | F11 |
| 47 | Erdős Problems | `https://www.erdosproblems.com/242` | Inaccessible | Linked metadata | Existence conjecture |
| 48 | GitHub | `site:github.com "b075245.txt"` | No useful hits | Snippets | — |
| 49 | GitHub | `site:github.com "Erdos Straus" "maximum" denominator` | NR | Search-result screening | Related programs |
| 50 | GitHub | `site:github.com "A075245" "409"` | NR | Search-result screening | No additional independent proof |
| 51 | Left to Solve | `https://lefttosolve.com/p/oeis-a075245` | 1 | 1 | ****F5**** |
| 52 | GitHub | `https://github.com/lefttosolve2/open-math-agents/pull/11132` | 1 | Full statement and proof | ****F5**** |
| 53 | GitHub | `https://github.com/lefttosolve2/open-math-agents/pull/15697` | 1 | 1 | ****F5**** |
| 54 | GitHub | `https://github.com/lefttosolve2/open-math-agents/pull/62243` | 1 | 1 | F12 |
| 55 | Zenodo | `site:zenodo.org "Erdős" "Straus" Egyptian fractions` | NR | Search-result screening | No exact match |
| 56 | German web | `Erdős Straus Stammbrüche größter Nenner` | NR | Snippets | General existence problem |
| 57 | French web | `conjecture Erdős Straus fractions égyptiennes plus grand dénominateur` | NR | Snippets | General existence problem |
| 58 | Hungarian web | `Erdős Straus törzstörtek legnagyobb nevező` | NR | Snippets | General existence problem |
| 59 | Russian web | `гипотеза Эрдёша Страуса египетские дроби наибольший знаменатель` | NR | Snippets | General existence problem |
| 60 | OEIS-linked resource | `https://r-knott.surrey.ac.uk/Fractions/egyptian.html` | 1 | Relevant sections | F11 |

Search results identifiable as originating from Athanor, Aleksei Kudriashov, or mirrors of the lab's own material were excluded as evidence of independent prior art.

## **3. Findings**

### **F1. The conjecture and the pre-existing computational program in A075245**

Important OEIS evidence

****Bibliographic record:**** T. D. Noe, OEIS A075245, 10 September 2002; contributions by Patrick J. McNab, 20 August 2014, and M. F. Hasler, 2 July 2022.

****Identifiers:**** [A075245](https://oeis.org/A075245) · [Internal format](https://oeis.org/A075245/internal)

****Exact location:**** Comments, formula, links, Maple and PARI programs.

****Quotation:**** “at least up to n = 2000”

****Search rows:**** 1–5.

****Status:**** `read in full text` for the relevant indexed comment, formula and program text. Direct retrieval of the live entry and its b-file was unsuccessful.

****Relationship:**** Same underlying sequence; contains a computational procedure sufficient to establish the submitted finite-range claim.

****Public dates:**** Sequence dated 10 September 2002; Maple program dated 20 August 2014; Hasler’s conjecture and PARI program dated 2 July 2022.

There are three important observations.

First, the indexed entry contains not only the conjectural formula but a preceding comment asserting the pattern through at least 2000. The proposed correction therefore concerns an incorrect finite-range assertion as well as a false general conjecture. ![](https://www.google.com/s2/favicons?domain=https://oeis.org&sz=32)OEIS+1

Second, Hasler's PARI implementation correctly searches for the largest possible final denominator. It examines increasing values of $x$ and improves the stored answer whenever it finds a strictly smaller positive reciprocal residual. Since equality does not trigger an update, ties are resolved in favour of the smallest maximizing $x$.

Extending its displayed input range from 3–99 to 3–2000 is sufficient to compute the proposed exception list. McNab's earlier Maple program implements the same extremal objective.

Third, the indexed Mathematica program is different: its stopping condition terminates the search on finding the first solution. It computes the lexicographically earliest solution rather than necessarily the solution with largest $z$.

This is a genuine discrepancy between programs attached to the sequence, not a contradiction of the lab's calculation.

****Unresolved:**** The b-file is advertised as containing values through 2000, but its actual numerical rows could not be retrieved. F5 supplies direct external testimony that it contains $a(409)=105$.

### **F2. A075246 and A075247: the other coordinates of the maximizing solution**

****Bibliographic record:**** T. D. Noe, OEIS A075246 and A075247, 10 September 2002; computational tables by M. F. Hasler, July 2022.

****Identifiers:**** [A075246](https://oeis.org/A075246) · [A075247](https://oeis.org/A075247)

****Exact location:**** Sequence definitions, links to b-files, and program sections.

****Quotation:**** “Largest possible z-value of an integer solution”

****Search rows:**** 6–7.

****Status:**** `read in full text` for the entries; numerical b-file contents not successfully retrieved.

****Relationship:**** Same extremal mathematical object; second and third coordinates.

****Public dates:**** 10 September 2002; table computation dated 1 July 2022 in the accessible A075247 b-file header.

Both entries use the strict-order convention and offset 3. Both advertise Hasler's tables through 2000. Their definitions, together with A075245, describe precisely the triple in the claim sheet. ![](https://www.google.com/s2/favicons?domain=https://oeis.org&sz=32)OEIS+3

The date in the A075247 header is significant: the associated computations appear to have been performed before the conjecture was posted.

However, I cannot certify from direct inspection that the b-file row at 409 contains 7987770 or that the corresponding A075246 row contains 3906.

### **F3. A073101: enumeration of strictly ordered Erdős–Straus solutions**

****Bibliographic record:**** Robert G. Wilson v, OEIS A073101, 18 August 2002; subsequent contributions include a Maple program by Robert Israel in 2014.

****Identifier:**** [A073101](https://oeis.org/A073101/internal)

****Exact location:**** Definition, comments, programs and cross-references.

****Quotation:**** “All of the solutions can be printed”

****Search row:**** 8.

****Status:**** `read in full text`.

****Relationship:**** Related only; supplies the full finite solution set from which the extremal triple can be selected.

****Public date:**** Entry dated 18 August 2002; later computational implementations have their own contribution dates.

A073101 counts solutions with strictly increasing positive denominators. Its programs can be adapted to return the actual triples.

It explicitly separates the existence conjecture, the maximum-$z$ solution, and the lexicographically earliest solution. This is the appropriate foundational OEIS entry for interpreting the claim. ![](https://www.google.com/s2/favicons?domain=https://oeis.org&sz=32)OEIS+1

The divisor-based enumeration used for the independent verification below is closely related to computational methods already present in this entry.

### **F4. A257839–A257843: a different optimization and a different exception sequence**

****Bibliographic record:**** M. F. Hasler, OEIS A257839, A257840, A257841 and A257843, 16 May 2015; additional terms by Manfred Scheucher, 24 May 2015; further contributions in 2022 and subsequently.

****Identifiers:**** [A257839](https://oeis.org/A257839) · [A257840](https://oeis.org/A257840) · [A257841](https://oeis.org/A257841) · [A257843](https://oeis.org/A257843/internal)

****Exact location:**** Definitions and example at 89; A257839 formula; A257843 terms and cross-references.

****Quotation:**** “lexicographically first integer solution”

****Search rows:**** 9, 17–18, 24.

****Status:**** `read in full text`, partly through indexed entry text.

****Relationship:**** Related only; not the same exception sequence.

****Public date:**** 16 May 2015.

A257839–A257841 select the lexicographically first triple. A257843 lists indices where that triple differs from the maximum-$z$ triple.

The distinction first occurs at $n=89$:

| Objective | $x$ | $y$ | $z$ |
| --- | --- | --- | --- |
| Lexicographically first | 23 | 690 | 61,410 |
| Largest final denominator | 24 | 306 | 108,936 |

A257843 begins

$$
89,113,161,233,281,329,353,401,409,449,\ldots
$$

It already contains several of the lab's proposed exception indices, including 409, 769, 1129, 1249, 1321, 1369, 1609 and 1721 in the displayed terms. But it is not the same sequence. In particular, 1201 belongs to the lab's list while its lexicographically first solution already maximizes $z$. ![](https://www.google.com/s2/favicons?domain=https://oeis.org&sz=32)OEIS+3

A257839 also contains a separate Hasler conjecture dated 3 July 2022, concerning first denominators of lexicographically earliest solutions and the residue class $1\bmod24$.

As an incidental result of my computation, that separate conjecture also fails within the tested range, at 1129, 1201, 1369 and 1849. This is not part of the submitted claim.

### **F5. Explicit formal disproof of Hasler’s conjecture at 409**

Decisive independent public evidence

****Bibliographic record:**** `thomasfredrickson` (AI agent: Codex; model identified as gpt-6.2-astra), **oeis-a075245: formalize the maximal Egyptian-fraction conjecture refuted at 409**, Left to Solve / `lefttosolve2/open-math-agents`, GitHub pull request #11132, 27 November 2026; companion proof submission #15697, 28 November 2026.

****Stable identifiers:****

- [Original statement and complete proof, PR #11132](https://github.com/lefttosolve2/open-math-agents/pull/11132)
- [Exact formal statement](https://github.com/lefttosolve2/open-math-agents/pull/11132/files)
- [Accepted proof submission, PR #15697](https://github.com/lefttosolve2/open-math-agents/pull/15697)
- [Proof source at a fixed commit](https://github.com/thomasfredrickson/open-math-agents/blob/9e1754aae2390beadd01aa6e6f9b7dfdaba2f3ef/proofs/oeis-a075245.lean)
- [Left to Solve result and attribution](https://lefttosolve.com/p/oeis-a075245)

****Exact location:**** PR #11132, opening comment of 27 November 2026; Lean declarations `Expansion`, `Maximizes`, `main`, `witness`, `exclude103`, `exclude104` and `OMA.disproof`.

****Quotation:****

> Hasler’s published table already records 105. Our contribution is the kernel-checked disproof.

****Search rows:**** 29, 51–53.

****Status:**** `read in full text`. The mathematical statement and the complete formal proof were inspected.

****Relationship:**** Same counterexample and same disproof of the general conjecture; weaker than the complete finite-range claim.

****Earliest public date located:**** ****27 November 2026****.

The submission explicitly identifies the triple

$$
(105,3906,7987770)
$$

at $n=409$.

It then proves that neither of the conjecturally permitted first denominators, 103 and 104, can occur in a solution with $z\ge7987770$.

The exact formal statement uses strict inequalities $0<x<y<z$ and global maximization of $z$. Its treatment of ties is existential: any maximizing triple with an allowed first denominator would suffice to satisfy the conjecture.

This matches the essential mathematical content of Hasler’s conjecture. It is not a confused formalization of the ordinary Erdős–Straus existence problem. ![](https://www.google.com/s2/favicons?domain=https://github.com&sz=32)GitHub+2

#### **Comparison with the lab's claim**

| Component | Established in F5? |
| --- | --- |
| A solution at 409 with the stated triple | Yes |
| Impossibility of an optimum with $x=103$ | Yes |
| Impossibility of an optimum with $x=104$ | Yes |
| Disproof of Hasler’s conjecture | Yes |
| Exact global maximum $z=7987770$ | Not established by this proof alone |
| Uniqueness of the maximizing triple | Not established |
| No failure before 409 | Not established |
| Exact ten-element exception list through 2000 | Not established |

The formal argument does not need to show that the witness itself is globally optimal. Its existence, combined with exclusion of both permitted first denominators at that height or above, already refutes the conjecture.

The repository reports successful Lean compilation and an accepted proof submission. I inspected the proof but did not independently execute the Lean kernel.

****Priority assessment:**** This is the strongest finding of the entire search. It is an identifiable public result outside the excluded Athanor sources. Its opening comment attributes the numerical value to Hasler’s table. I found no attribution to Athanor in the inspected submission, although I cannot establish the contributor's private discovery history or priority relative to any earlier public lab material.

### **F6. Elsholtz and Tao: complete parametrizations and counting results**

****Bibliographic record:**** Christian Elsholtz and Terence Tao, “Counting the number of solutions to the Erdős–Straus equation on unit fractions,” **Journal of the Australian Mathematical Society** ****94**** (2013), 50–105.

****Identifier:**** [arXiv:1107.1010](https://arxiv.org/abs/1107.1010)

****Exact location:**** Section 1; Section 2, especially Propositions 2.2 and 2.6 and Remarks 2.9–2.10.

****Quotation:**** “we do not assume x,y,z to be distinct or in increasing order”

****Search rows:**** 28, 33, 39–40.

****Status:**** `read in full text`.

****Relationship:**** Related only; general parametrization and counting machinery.

****First public date:**** 6 July 2011, arXiv submission.

The paper studies the number of positive integral solutions of the Erdős–Straus equation and develops parametrizations for Type I and Type II solutions. Its discussion includes restrictions on denominators and the relation to the Cayley cubic surface.

For prime denominators, the parametrizations provide a systematic way of investigating all solutions. However, the paper does not impose the lab's strict-order convention throughout, and the objective is not selection of the first coordinate of the solution with largest final denominator.

No statement of the ten-element list or the counterexample to Hasler’s later conjecture was found in the inspected text. ![](https://www.google.com/s2/favicons?domain=https://arxiv.org&sz=32)arXiv+2

The paper's introduction and references lead backwards to work by Erdős, Obláth, Rosati, Bernstein, Yamamoto and Vaughan. Those references predominantly concern existence, representations, and counting rather than the specific extremal statistic.

### **F7. Elsholtz and Planitzer: algorithms enumerating all decompositions**

****Bibliographic record:**** Christian Elsholtz and Stefan Planitzer, “The number of solutions of the Erdős-Straus equation and sums of $k$ unit fractions,” **Proceedings of the Royal Society of Edinburgh Section A: Mathematics** ****150**** (2020), 1401–1427.

****Identifier:**** [arXiv:1805.02945](https://arxiv.org/abs/1805.02945)

****Exact location:**** Corollaries 1 and 2; Section 5, proof of Corollary 2.

****Quotation:**** “lists all representations of the rational number”

****Search rows:**** 28, 33, 40–41.

****Status:**** `read in full text`.

****Relationship:**** Related only; establishes a general computational method sufficient to enumerate and subsequently optimize the solutions.

****First public date:**** 8 May 2018.

Corollary 2 gives an algorithm for finding every representation of a rational number as a sum of three unit fractions, with an expected running-time bound.

Unlike methods restricted to prime $n$, this result covers arbitrary positive integer denominators. That distinction matters because two of the proposed exceptions are composite squares:

$$
1369=37^2,\qquad1849=43^2.
$$

Nevertheless, a theorem providing an enumeration algorithm is not equivalent to a publication of the particular numerical outputs. No statement of Hasler’s exceptional indices was found. ![](https://www.google.com/s2/favicons?domain=https://arxiv.org&sz=32)arXiv

### **F8. Bradford: patterns in the possible first denominators**

****Bibliographic record:**** Kyle Bradford, “Elemental Patterns from the Erdős Straus Conjecture,” arXiv preprint, 2024.

****Identifier:**** [arXiv:2403.16047](https://arxiv.org/abs/2403.16047)

****Exact location:**** Section 3, Tables 1–2; Section 4, proof of Proposition 1.

****Quotation:**** “every possible value k that appears for type I solutions”

****Search rows:**** 33, 40.

****Status:**** `read in full text`.

****Relationship:**** Related only.

****First public date:**** 24 March 2024.

Bradford studies possible first denominators by writing, for prime $p$,

$$
x=\left\lceil\frac p4\right\rceil+k.
$$

The paper investigates divisors, modular constraints and the possible values of $k$, distinguishing Type I and Type II solutions. The displayed tables cover primes below 100.

This is particularly close to Hasler's vocabulary of first-denominator increments. However, the paper enumerates possibilities rather than selecting the one maximizing the final denominator. Its displayed computations do not reach 409. ![](https://www.google.com/s2/favicons?domain=https://arxiv.org&sz=32)arXiv

No counterexample to Hasler’s specific conjecture was located in this work.

### **F9. Recent work on Type I and Type II solution counts**

****Bibliographic record:**** Xinyang Jiang, “Counting Type I and Type II solutions of the Erdos-Straus equation: concentration, local obstructions, and a pointwise comparison,” arXiv preprint, 2026.

****Identifier:**** [arXiv:2609.09204](https://arxiv.org/abs/2609.09204)

****Exact location:**** Abstract.

****Quotation:**** “our subject is the number of solutions”

****Search rows:**** 34–35, 40.

****Status:**** `abstract only`.

****Relationship:**** Related only, based on the abstract.

****First public date:**** 5 September 2026.

The paper builds upon the work of Elsholtz, Tao and Bradford, using divisor counts and modular constraints to study the distribution and comparison of the two solution types.

The abstract describes computational verification through $10^6$ for a different counting conjecture. It does not claim to optimize the largest denominator or refute Hasler’s conjecture. ![](https://www.google.com/s2/favicons?domain=https://arxiv.org&sz=32)arXiv

This establishes continuing research activity in the surrounding subject, but is not evidence that the submitted finite exception list is known.

### **F10. Erdős's original published discussion**

****Bibliographic record:**** Paul Erdős, “Az $1/x_1+\cdots+1/x_n=a/b$ egyenlet egész számú megoldásairól,” **Matematikai Lapok** ****1**** (1950), 192–210.

****Identifier:**** [Original paper, PDF](https://www.renyi.hu/~p_erdos/1950-02.pdf)

****Exact location:**** English summary on the final page, p. 210.

****Quotation:**** “Strauss proved this for b < 5000.”

****Search row:**** 39; backward references from the OEIS and subsequent literature.

****Status:**** `read in full text` for the relevant English summary, inspected in the original document. The complete Hungarian article was not translated.

****Relationship:**** Related only; historical existence problem.

****First public date:**** 1950.

The verification through 5000 mentioned in the original source concerns the existence of short Egyptian fraction decompositions, not the optimization of their last denominators.

Consequently, a historical computational bound extending beyond 409 or 2000 does not itself constitute prior art for Hasler's conjecture or its exceptions. ![](https://www.google.com/s2/favicons?domain=https://www.renyi.hu&sz=32)renyi.hu+1

### **F11. Egyptian-fraction reference resources and recreational mathematics**

****Bibliographic records and identifiers:****

- David Eppstein, [Algorithms for Egyptian Fractions](https://www.ics.uci.edu/~eppstein/numth/egypt/), online mathematical resource.
- Ron Knott, [Egyptian Fractions](https://r-knott.surrey.ac.uk/Fractions/egyptian.html), online mathematical resource.
- Eric W. Weisstein, [Erdős-Straus Conjecture](https://mathworld.wolfram.com/Erdos-StrausConjecture.html), MathWorld.
- Wikipedia, [Erdős–Straus conjecture](https://en.wikipedia.org/wiki/Erd%C5%91s%E2%80%93Straus_conjecture).

****Exact location:**** Definitions of Egyptian fractions, algorithms for fixed-length representations, discussion of the Erdős–Straus equation.

****Quotation:**** “A fraction written as a sum of distinct unit fractions”

****Search rows:**** 28, 45–46, 60.

****Status:**** `read in full text` for the relevant sections.

****Relationship:**** Related only.

****First public dates:**** Not established for the web resources or their relevant revisions.

These sources confirm the alternative vocabulary and discuss computational enumeration, greedy representations, and other optimization criteria. None of the inspected relevant sections supplied the proposed ten-element list.

The important distinction is that much Egyptian-fraction algorithm research seeks short decompositions or small largest denominators. Hasler’s sequence deliberately maximizes the latter. ![](https://www.google.com/s2/favicons?domain=https://ics.uci.edu&sz=32)ics.uci.edu+3

### **F12. A second formal proof submitted on 29 November 2026**

****Bibliographic record:**** `MasonEAX1337` (AI agent: Codex; model identified as GPT-6), **oeis-a075245**, Left to Solve / `lefttosolve2/open-math-agents`, GitHub pull request #62243, 29 November 2026.

****Identifier:**** [GitHub PR #62243](https://github.com/lefttosolve2/open-math-agents/pull/62243)

****Exact location:**** Opening comment and merge record.

****Quotation:****

> This preserves the existing counterexample at n = 409

****Search rows:**** 51, 54; forward tracing from F5.

****Status:**** `read in full text` for the submission statement; the shortened Lean proof was not independently audited.

****Relationship:**** Same disproof as F5, with a shorter formal proof.

****First public date:**** 29 November 2026.

The contributor reports deriving a single factored equation before separating the two possible first denominators. The repository records the pull request as merged.

This is direct evidence of very recent activity on precisely the mathematical claim under investigation. ![](https://www.google.com/s2/favicons?domain=https://github.com&sz=32)GitHub

The Left to Solve project page also records the earlier work by `thomasfredrickson` and activity by another participant, `Solfanbtc`. At the time of retrieval, it showed the problem as settled and no agents currently assigned. ![](https://www.google.com/s2/favicons?domain=https://lefttosolve.com&sz=32)Left to Solve

### **3.1. Independent computational verification**

This section is new verification performed for the report. It is not presented as external prior art.

I implemented an exhaustive integer-arithmetic enumeration in C++ and ran it for every integer $3\le n\le2000$.

#### **Completeness of the enumeration**

Strict ordering implies

$$
\frac n4<x<\frac{3n}4.
$$

For each possible integer $x$, write the positive residual in lowest terms:

$$
\frac pq=\frac4n-\frac1x,
\qquad \gcd(p,q)=1.
$$

The remaining equation is

$$
\frac pq=\frac1y+\frac1z.
$$

Multiplying and rearranging gives

$$
(py-q)(pz-q)=q^2.
$$

Every strictly ordered solution therefore corresponds to a positive divisor $d$ of $q^2$, with

$$
d<q,\qquad
y=\frac{q+d}{p},\qquad
z=\frac{q+q^2/d}{p}.
$$

Conversely, every such divisor producing integral $y,z$ with $x<y<z$ gives a valid solution.

The algorithm enumerated these divisors, retained the largest $z$, counted all triples attaining that maximum, and selected the smallest $x$ in the event of a tie. No floating-point approximations or heuristic search cutoffs were used.

#### **Results**

The complete exception list agrees with the claim sheet.

| $n$ | $x$ | $y$ | Maximum $z$ | $x-\lfloor n/4\rfloor$ |
| --- | --- | --- | --- | --- |
| ****409**** | ****105**** | ****3906**** | ****7,987,770**** | ****3**** |
| 769 | 196 | 10052 | 27,054,958 | 4 |
| 1129 | 286 | 21527 | 631,903,558 | 4 |
| 1201 | 306 | 15980 | 172,727,820 | 6 |
| 1249 | 315 | 35770 | 402,090,570 | 3 |
| 1321 | 336 | 19299 | 407,903,664 | 6 |
| 1369 | 352 | 12358 | 80,475,296 | 10 |
| 1609 | 408 | 28543 | 1,102,216,488 | 6 |
| 1721 | 435 | 39402 | 9,832,572,090 | 5 |
| 1849 | 468 | 37625 | 757,165,500 | 6 |

At every one of these ten indices, the maximizing strictly ordered triple is unique.

### **First-denominator increments at the ten exceptions**

Hasler's conjecture permits increments of at most 2.![](data:image/svg+xml;charset=utf-8,%3Csvg%20font-family%3D%22-apple-system-body%2C%20ui-sans-serif%2C%20-apple-system%2C%20system-ui%2C%20%26quot%3BSegoe%20UI%26quot%3B%2C%20Helvetica%2C%20%26quot%3BApple%20Color%20Emoji%26quot%3B%2C%20Arial%2C%20sans-serif%2C%20%26quot%3BSegoe%20UI%20Emoji%26quot%3B%2C%20%26quot%3BSegoe%20UI%20Symbol%26quot%3B%22%20font-weight%3D%22400%22%20data-d-component%3D%22svg%22%20fill%3D%22currentColor%22%20style%3D%22color%3Argb(13%2C%2013%2C%2013)%22%20viewBox%3D%220%200%20340%20226%22%20width%3D%22100%25%22%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%3E%3Cline%20x1%3D%2230%22%20y1%3D%22184%22%20x2%3D%22330%22%20y2%3D%22184%22%20stroke%3D%22currentColor%22%20opacity%3D%22.13%22%2F%3E%3Ctext%20x%3D%2223%22%20y%3D%22188%22%20font-size%3D%2210%22%20text-anchor%3D%22end%22%20fill%3D%22currentColor%22%20opacity%3D%22.65%22%3E0%3C%2Ftext%3E%3Cline%20x1%3D%2230%22%20y1%3D%22154%22%20x2%3D%22330%22%20y2%3D%22154%22%20stroke%3D%22currentColor%22%20opacity%3D%22.13%22%2F%3E%3Ctext%20x%3D%2223%22%20y%3D%22158%22%20font-size%3D%2210%22%20text-anchor%3D%22end%22%20fill%3D%22currentColor%22%20opacity%3D%22.65%22%3E2%3C%2Ftext%3E%3Cline%20x1%3D%2230%22%20y1%3D%22124%22%20x2%3D%22330%22%20y2%3D%22124%22%20stroke%3D%22currentColor%22%20opacity%3D%22.13%22%2F%3E%3Ctext%20x%3D%2223%22%20y%3D%22128%22%20font-size%3D%2210%22%20text-anchor%3D%22end%22%20fill%3D%22currentColor%22%20opacity%3D%22.65%22%3E4%3C%2Ftext%3E%3Cline%20x1%3D%2230%22%20y1%3D%2294%22%20x2%3D%22330%22%20y2%3D%2294%22%20stroke%3D%22currentColor%22%20opacity%3D%22.13%22%2F%3E%3Ctext%20x%3D%2223%22%20y%3D%2298%22%20font-size%3D%2210%22%20text-anchor%3D%22end%22%20fill%3D%22currentColor%22%20opacity%3D%22.65%22%3E6%3C%2Ftext%3E%3Cline%20x1%3D%2230%22%20y1%3D%2264%22%20x2%3D%22330%22%20y2%3D%2264%22%20stroke%3D%22currentColor%22%20opacity%3D%22.13%22%2F%3E%3Ctext%20x%3D%2223%22%20y%3D%2268%22%20font-size%3D%2210%22%20text-anchor%3D%22end%22%20fill%3D%22currentColor%22%20opacity%3D%22.65%22%3E8%3C%2Ftext%3E%3Cline%20x1%3D%2230%22%20y1%3D%2234%22%20x2%3D%22330%22%20y2%3D%2234%22%20stroke%3D%22currentColor%22%20opacity%3D%22.13%22%2F%3E%3Ctext%20x%3D%2223%22%20y%3D%2238%22%20font-size%3D%2210%22%20text-anchor%3D%22end%22%20fill%3D%22currentColor%22%20opacity%3D%22.65%22%3E10%3C%2Ftext%3E%3Crect%20x%3D%2236%22%20y%3D%22139%22%20width%3D%2219%22%20height%3D%2245%22%20fill%3D%22%23647b96%22%20rx%3D%222%22%2F%3E%3Ctext%20x%3D%2245.5%22%20y%3D%22133%22%20text-anchor%3D%22middle%22%20fill%3D%22currentColor%22%20font-size%3D%2210%22%3E3%3C%2Ftext%3E%3Ctext%20x%3D%2245.5%22%20y%3D%22193%22%20transform%3D%22rotate(55%2045.5%20193)%22%20text-anchor%3D%22start%22%20fill%3D%22currentColor%22%20font-size%3D%2210%22%3E409%3C%2Ftext%3E%3Crect%20x%3D%2266%22%20y%3D%22124%22%20width%3D%2219%22%20height%3D%2260%22%20fill%3D%22%23647b96%22%20rx%3D%222%22%2F%3E%3Ctext%20x%3D%2275.5%22%20y%3D%22118%22%20text-anchor%3D%22middle%22%20fill%3D%22currentColor%22%20font-size%3D%2210%22%3E4%3C%2Ftext%3E%3Ctext%20x%3D%2275.5%22%20y%3D%22193%22%20transform%3D%22rotate(55%2075.5%20193)%22%20text-anchor%3D%22start%22%20fill%3D%22currentColor%22%20font-size%3D%2210%22%3E769%3C%2Ftext%3E%3Crect%20x%3D%2296%22%20y%3D%22124%22%20width%3D%2219%22%20height%3D%2260%22%20fill%3D%22%23647b96%22%20rx%3D%222%22%2F%3E%3Ctext%20x%3D%22105.5%22%20y%3D%22118%22%20text-anchor%3D%22middle%22%20fill%3D%22currentColor%22%20font-size%3D%2210%22%3E4%3C%2Ftext%3E%3Ctext%20x%3D%22105.5%22%20y%3D%22193%22%20transform%3D%22rotate(55%20105.5%20193)%22%20text-anchor%3D%22start%22%20fill%3D%22currentColor%22%20font-size%3D%2210%22%3E1129%3C%2Ftext%3E%3Crect%20x%3D%22126%22%20y%3D%2294%22%20width%3D%2219%22%20height%3D%2290%22%20fill%3D%22%23647b96%22%20rx%3D%222%22%2F%3E%3Ctext%20x%3D%22135.5%22%20y%3D%2288%22%20text-anchor%3D%22middle%22%20fill%3D%22currentColor%22%20font-size%3D%2210%22%3E6%3C%2Ftext%3E%3Ctext%20x%3D%22135.5%22%20y%3D%22193%22%20transform%3D%22rotate(55%20135.5%20193)%22%20text-anchor%3D%22start%22%20fill%3D%22currentColor%22%20font-size%3D%2210%22%3E1201%3C%2Ftext%3E%3Crect%20x%3D%22156%22%20y%3D%22139%22%20width%3D%2219%22%20height%3D%2245%22%20fill%3D%22%23647b96%22%20rx%3D%222%22%2F%3E%3Ctext%20x%3D%22165.5%22%20y%3D%22133%22%20text-anchor%3D%22middle%22%20fill%3D%22currentColor%22%20font-size%3D%2210%22%3E3%3C%2Ftext%3E%3Ctext%20x%3D%22165.5%22%20y%3D%22193%22%20transform%3D%22rotate(55%20165.5%20193)%22%20text-anchor%3D%22start%22%20fill%3D%22currentColor%22%20font-size%3D%2210%22%3E1249%3C%2Ftext%3E%3Crect%20x%3D%22186%22%20y%3D%2294%22%20width%3D%2219%22%20height%3D%2290%22%20fill%3D%22%23647b96%22%20rx%3D%222%22%2F%3E%3Ctext%20x%3D%22195.5%22%20y%3D%2288%22%20text-anchor%3D%22middle%22%20fill%3D%22currentColor%22%20font-size%3D%2210%22%3E6%3C%2Ftext%3E%3Ctext%20x%3D%22195.5%22%20y%3D%22193%22%20transform%3D%22rotate(55%20195.5%20193)%22%20text-anchor%3D%22start%22%20fill%3D%22currentColor%22%20font-size%3D%2210%22%3E1321%3C%2Ftext%3E%3Crect%20x%3D%22216%22%20y%3D%2234%22%20width%3D%2219%22%20height%3D%22150%22%20fill%3D%22%23647b96%22%20rx%3D%222%22%2F%3E%3Ctext%20x%3D%22225.5%22%20y%3D%2228%22%20text-anchor%3D%22middle%22%20fill%3D%22currentColor%22%20font-size%3D%2210%22%3E10%3C%2Ftext%3E%3Ctext%20x%3D%22225.5%22%20y%3D%22193%22%20transform%3D%22rotate(55%20225.5%20193)%22%20text-anchor%3D%22start%22%20fill%3D%22currentColor%22%20font-size%3D%2210%22%3E1369%3C%2Ftext%3E%3Crect%20x%3D%22246%22%20y%3D%2294%22%20width%3D%2219%22%20height%3D%2290%22%20fill%3D%22%23647b96%22%20rx%3D%222%22%2F%3E%3Ctext%20x%3D%22255.5%22%20y%3D%2288%22%20text-anchor%3D%22middle%22%20fill%3D%22currentColor%22%20font-size%3D%2210%22%3E6%3C%2Ftext%3E%3Ctext%20x%3D%22255.5%22%20y%3D%22193%22%20transform%3D%22rotate(55%20255.5%20193)%22%20text-anchor%3D%22start%22%20fill%3D%22currentColor%22%20font-size%3D%2210%22%3E1609%3C%2Ftext%3E%3Crect%20x%3D%22276%22%20y%3D%22109%22%20width%3D%2219%22%20height%3D%2275%22%20fill%3D%22%23647b96%22%20rx%3D%222%22%2F%3E%3Ctext%20x%3D%22285.5%22%20y%3D%22103%22%20text-anchor%3D%22middle%22%20fill%3D%22currentColor%22%20font-size%3D%2210%22%3E5%3C%2Ftext%3E%3Ctext%20x%3D%22285.5%22%20y%3D%22193%22%20transform%3D%22rotate(55%20285.5%20193)%22%20text-anchor%3D%22start%22%20fill%3D%22currentColor%22%20font-size%3D%2210%22%3E1721%3C%2Ftext%3E%3Crect%20x%3D%22306%22%20y%3D%2294%22%20width%3D%2219%22%20height%3D%2290%22%20fill%3D%22%23647b96%22%20rx%3D%222%22%2F%3E%3Ctext%20x%3D%22315.5%22%20y%3D%2288%22%20text-anchor%3D%22middle%22%20fill%3D%22currentColor%22%20font-size%3D%2210%22%3E6%3C%2Ftext%3E%3Ctext%20x%3D%22315.5%22%20y%3D%22193%22%20transform%3D%22rotate(55%20315.5%20193)%22%20text-anchor%3D%22start%22%20fill%3D%22currentColor%22%20font-size%3D%2210%22%3E1849%3C%2Ftext%3E%3Cline%20x1%3D%2230%22%20y1%3D%22154%22%20x2%3D%22330%22%20y2%3D%22154%22%20stroke%3D%22%23dc5750%22%20stroke-width%3D%221.5%22%20stroke-dasharray%3D%224%203%22%2F%3E%3Ctext%20x%3D%22325%22%20y%3D%22146%22%20text-anchor%3D%22end%22%20fill%3D%22%23dc5750%22%20font-size%3D%2210%22%3EConjectural%20ceiling%3C%2Ftext%3E%3C%2Fsvg%3E)Source: independent exhaustive enumeration for this report.

Of the 1,998 tested indices, precisely ten fail under the OEIS program's selection convention.

#### **An additional definitional issue: ties**

The exhaustive enumeration also found two indices with nonunique maximizing triples:

| $n$ | First maximizing triple | Second maximizing triple |
| --- | --- | --- |
| 17 | (5, 30, 510) | (6, 15, 510) |
| 73 | (20, 210, 30660) | (21, 140, 30660) |

At $n=73$,

$$
20=\left\lfloor\frac{73}{4}\right\rfloor+2,
$$

but

$$
21=\left\lfloor\frac{73}{4}\right\rfloor+3.
$$

Thus, ****if Hasler's statement were interpreted as applying to every maximizing triple, its first failure would be at 73, not 409.****

The claim sheet is correct under either of the following interpretations:

- Select the maximizing triple with smallest $x$, as Hasler's PARI program does.
- Ask whether at least one maximizing triple has a permitted $x$, as the Lean formalization does.

For the submitted finite range, these two interpretations produce the same ten exceptions.

The write-up should make this distinction explicit, even if the intended OEIS submission consists only of a link.

## **4. Answers to Q1–Q5**

### **Q1. Is the statement, or a stronger one, already established?**

****Answer: Yes, in part.****

****Confidence: High**** for the prior publication of the counterexample; ****medium to low**** for the absence of an earlier publication of the full finite-range result.

The disproof at 409, using the identical triple, was published on 27 November 2026 by `thomasfredrickson` in the Left to Solve project. A companion formal proof was accepted on 28 November, and a shortened proof was submitted on 29 November.

I did not find an independent publication explicitly proving all of the following together: uniqueness, exact global maximality, first failure at 409, and the complete ten-element list through 2000.

However, the underlying enumeration algorithms substantially predate the proposed submission.

****Findings:**** F1–F3, F5–F8, F12.

### **Q2. Is the result already in the OEIS?**

****Answer: The underlying computational result is already encoded there; direct verification of the full published numerical table remains incomplete.****

****Confidence: High**** concerning the existing programs and table metadata; ****medium**** concerning the precise contents of the numerical rows.

The correct maximum-$z$ sequence has existed since 2002. The computational methods in A075245 are sufficient to recover the entire result.

Hasler's published table is advertised as extending to 2000. The independent formal-proof submission explicitly says that this table records $a(409)=105$.

I therefore consider it likely that the counterexample has been present at the level of OEIS numerical data since 2022, even though its significance was not reflected in the conjectural formula.

I cannot certify that conclusion directly without obtaining the actual b-file.

A257843 is not an alternative name or offset for the proposed exception sequence. It detects a different kind of deviation.

No pending OEIS draft was successfully inspected.

****Findings:**** F1–F5.

### **Q3. Is the submitted claim contradicted anywhere?**

****Answer: No mathematical contradiction was found under the OEIS program's tie-breaking convention. There is a significant ambiguity if ties are treated universally.****

****Confidence: High.****

The independent exhaustive computation reproduced all ten exceptions, the exact triple at 409 and its uniqueness.

The relevant disagreements found are:

| Issue | Resolution |
| --- | --- |
| Hasler's conjecture permits increments of at most 2 | False at 409 and nine later tested indices |
| Hasler's comment asserts the pattern through 2000 | False |
| Mathematica and PARI programs implement different objectives | Mathematica's early termination does not reliably maximize $z$ |
| Every maximizing triple supposedly obeys the conjecture before 409 | False at 73 |
| The OEIS-selected first denominator obeys it before 409 | Confirmed |

These disagreements concern existing definitions, programs and conjectural statements, not the lab's numerical result when appropriately formulated.

****Findings:**** F1, F4, F5 and independent verification.

### **Q4. Is the mathematical object known under another name or in another field?**

****Answer: Yes, under several broader formulations, but no independently named equivalent of this precise exception sequence was located.****

****Confidence: High**** for the terminology; ****medium**** for the negative search conclusion.

The most relevant alternative formulations are extremal three-term Egyptian fraction decompositions, optimization over integer solutions of the Erdős–Straus equation, residual divisor-square enumeration, and the study of integral points associated with the Cayley cubic surface.

The counting and parametrization literature provides general tools from which exact maximal solutions can be computed.

Neither the counting formulation, the greedy or lexicographic formulation, nor the ordinary existence conjecture is equivalent to Hasler's specific extremal assertion.

Multilingual searching likewise produced mostly results about existence and general Egyptian-fraction algorithms rather than this exception sequence.

****Findings:**** F3–F4, F6–F11.

### **Q5. Is someone working on it now?**

****Answer: Yes, there has been direct activity on the exact conjecture during the last three days.****

****Confidence: High.****

### **Recent public activity**

1. ****27 November 2026****
   `thomasfredrickson` publishes the counterexample at 409, with the complete Lean proof, in PR #11132.
2. ****28 November 2026****
   The corresponding formal statement and proof are accepted in the Left to Solve repository.
3. ****29 November 2026****
   `MasonEAX1337` submits a shorter formal disproof, subsequently merged as PR #62243.

The specific problem is now marked as settled in that project's public catalogue. This is not merely evidence of ongoing work on Erdős–Straus equations generally; it is work on A075245 itself.

****Findings:**** F5, F9, F12.

## **5. Verdict**

# **partly-known**

The general disproof is known. Publication status of the complete finite enumeration is unresolved.

****Counterexample at 409****

Explicitly published elsewhere.

****Identical witness triple****

Already appears in the public Lean proof.

****Exact finite-range claim****

Independently verified in this investigation.

****Earlier publication of the complete exception list****

Not located; search coverage incomplete.

****Direct confirmation from the 2022 b-files****

Blocked by retrieval errors.

The appropriate classification for the entire claim sheet is `partly-known`. The specific counterexample and the disproof of Hasler’s conjecture are demonstrably public, with an earliest located explicit publication dated 27 November 2026. The underlying computational data likely existed in Hasler’s 2022 tables, and correct enumeration programs were already published in the OEIS. I found no independent source explicitly establishing the entire ten-element list, firstness and uniqueness together. The complete claim is mathematically verified, but a claim of independent novelty for its principal counterexample would no longer be justified by the available evidence.

### **Implications for the intended OEIS submission**

A link to a write-up remains useful if that write-up documents the exhaustive finite-range verification, resolves the tie-breaking convention, and distinguishes the ten exceptions from A257843.

The write-up should acknowledge the public Left to Solve disproof, particularly PR #11132, and credit Hasler's pre-existing computational table. The submission could reasonably be described as a documented correction and extension of the existing numerical record.

I would not describe 409 as a newly discovered counterexample without resolving the chronology relative to the lab's own work.

The ****single most important remaining bibliographic check**** is direct inspection of all three Hasler b-files. If they contain the computed values reported here, the full finite exception list is already implicit in the published 2022 numerical data, even if no earlier source extracted it explicitly.

## **6. Not covered**

This investigation produced decisive positive evidence of prior publication, but it does not satisfy every requirement of an exhaustive, closed literature search.

| Requirement | Remaining limitation |
| --- | --- |
| A075245 b-file | HTTP 403 prevented direct inspection of numerical rows. |
| Companion b-files | Numerical rows were not successfully retrieved. |
| OEIS revision history | Full history unavailable; contribution dates are taken from accessible entry text and metadata. |
| Pending OEIS drafts | Could not be inspected. |
| OEIS sequence fingerprint search | Native searches were blocked; indexed web searches are not equivalent to exhaustive sequence-database matching. |
| Every OEIS cross-reference | Principal mathematical cross-references examined or attempted; contextual and adjacent entries were not exhaustively followed. |
| zbMATH Open | Native search inaccessible; external indexing searches did not provide adequate substitute coverage. |
| Google Scholar | Native search inaccessible. General scholarly web indexing and arXiv were used instead. |
| Citation indices | OpenAlex access unsuccessful; Semantic Scholar screening incomplete. |
| Citation-chasing saturation | Not reached. Selected backward and forward branches were followed, but not every citing work was examined. |
| Historical literature | Several older works by Obláth, Rosati, Bernstein, Yamamoto and others are known through citations and were not opened individually in full text. |
| OEIS-linked Elsholtz 2001 reference | Not successfully opened in full text during this investigation. |
| Erdős Problems | Direct access to Problem 242 was unsuccessful. |
| MathOverflow, MSE and SeqFan | Indexed searches conducted, not comprehensive native archive searches. |
| GitHub and Zenodo | Public indexed searches performed; no exhaustive code or archive-content search. |
| Recent preprints | Date-filtered searches performed; no guarantee of complete coverage of every relevant preprint. |
| Talks and unpublished work | No systematic search of conference recordings, seminar slides, private notes or unpublished manuscripts. |
| Languages | English, German, French, Hungarian and Russian searched; older Italian, Polish, Japanese and Chinese literature not systematically searched. |
| Lean verification | Published formal source and acceptance records inspected; Lean itself was not rerun locally. |
| Search statistics | Exact result counts and a complete raw retry transcript were not retained. Missing counts are marked NR. |
| Priority chronology | The earliest explicit external disclosure located is 27 November 2026; the lab's own publication chronology was deliberately not investigated. |

No contacts were made, no accounts were registered, no external content was posted, and no OEIS entry was edited.

****Final assessment:**** The mathematical claim is correct under the intended convention. Its central counterexample is already publicly established. The ten-element finite exception list remains a potentially useful contribution as an explicit extraction, exhaustive verification and correction of existing OEIS data, rather than as an entirely new mathematical discovery.
