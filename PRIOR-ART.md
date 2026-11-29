# Prior art and credit

On 2026-11-13, `https://oeis.org/search?q=id:A075245&fmt=text` returned one entry, retaining Hasler's 2022 conjecture and linking his table through n=2000. Claude Code's 2026-11-12 review reports that the linked b-file already records the ten exceptional values; the file was not retrieved here. ChatGPT's answer gave the arithmetic refutation and reported an exact search. No novelty claim is made for the numbers.

The answer cites Thomas Bloom, *Erdős Problems*, Problem 242, for the wider Erdős–Straus existence problem, and OEIS A073101, A075246 and A075247 for related solutions and coordinates. The wider existence problem is different from this maximal-denominator conjecture. These external sources were not independently re-read here; the literature search was not exhaustive.

## Literature search of 29 November 2026 (`athanor-oeis/LITERATURE-SEARCH.md`)

**Claim sheet.** Hasler's conjecture of 2 Jul 2022 fails first at n = 409 (maximiser (105, 3906, 7987770)) and, up to
2000, exactly at 409, 769, 1129, 1201, 1249, 1321, 1369, 1609, 1721, 1849. Sentinel (withheld from the agent): the
entry's own b-file holds these values.

**Passes.** (1) A ChatGPT agent, blind brief: `prior-art/2026-11-29-chatgpt/` (`REPORT.md` verbatim;
`IDENTIFIERS.md`: 35 identifiers, 34 resolve). It pointed to Hasler's tables but could not fetch the b-file; the
guide had compared it term by term this morning. (2) The guide: 12 queries, `prior-art/2026-11-29-guide/`.

**Findings read by the guide on 29 Nov 2026.** Left to Solve, problem `oeis-a075245`: the conjecture refuted in Lean
by an AI agent; pull request 11132 of `lefttosolve2/open-math-agents` created 27 Nov 2026 20:01 UTC, merged 28 Nov
00:09 UTC (GitHub API); a second proof in pull request 15697 (28 Nov). The page labels it "known result". This
repository is public since 12 Nov 2026. Reported by the agent and not opened by the guide: Elsholtz and Tao, and
Elsholtz and Planitzer, on counting and enumerating the solutions; A257839 to A257843 (a different optimisation with
its own exception list). The agent found no source with the list of ten failures.

**Verdict: `partly-known`.** The values are in the entry's own b-file, which contradicts the entry's conjecture
line. The explicit statement that the conjecture fails at 409: ours (public 12 Nov 2026) and, independently, the
Lean refutation of 27-28 Nov 2026. The list of the ten failures up to 2000 with the proof for 409: `not-found`
elsewhere, as of 29 Nov 2026.

**What follows.** The link may be submitted as a documented correction (title: the conjectured formula fails at ten
n <= 2000, first at n = 409); the write-up credits Hasler's b-file for the values and names the Lean refutation.

**Limits.** Google Scholar, Semantic Scholar and MathSciNet not reached; pending drafts of A075245 not examined.
