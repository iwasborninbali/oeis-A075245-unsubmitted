# Verification certificate

## Claim

At n=409 the unique maximum-z solution is (105,3906,7987770), contradicting the stated formula.

With least-x tie-breaking, there are ten formula failures in 3<=n<=2000, listed in the README.

At n=17 and n=73 the maximum z has solutions with different x.

## Evidence

| What | Program | Author and date | Coverage | Result |
|---|---|---|---|---|
| Human-checkable proof | `proof.md` | Adapted by OpenAI Codex from ChatGPT, 2026-11-12 | Formula refutation at 409; search bounds | Not machine-checked |
| Producer | `programs/divisor_search.py` | OpenAI Codex, 2026-11-13 | 3..2000 via divisors | Ten failures |
| Independent check | `verification/check.py` | OpenAI Codex, 2026-11-13 | Direct x,y search at 17,73,409 | Passed |

The two programs were separately written and share no code or tables; they share mathematical definitions and finite bounds. Guide review is recorded in `athanor-oeis/tasks/README.md`.

## Replayed for this repository

2026-11-13, Darwin arm64, Python 3.14.6: `python3 programs/divisor_search.py` produced the ten indices and unique 409 winner; `python3 verification/check.py` produced the displayed winners and `PASS`. Full outputs in `verification/logs/`.

## Not covered

The ten-index count has not been separately recomputed over the entire range here. The source review reports that the guide checked the published b-file; this repository did not retrieve it. The proof is not formally machine-checked. A tie convention requires editorial decision; existence for all n is not proved.

## Guide's independent check

12 November 2026: the guide reviewed the answer this repository is built from and recorded the verdict in
[athanor-oeis tasks/README.md](https://github.com/iwasborninbali/athanor-oeis/blob/main/tasks/README.md): REFUTED by the entry's own b-file; the guide checked the failures.
29 November 2026: the guide read `proof.md` step by step and recomputed its numbers: at n = 409, x = 103 has no
solution (A = 3, B = 103*409, both primes are 1 modulo 3, the divisor must be 2 modulo 3); x = 104 has its largest z at
d = 52, the triple (104, 6084, 4976712); x = 105 gives (105, 3906, 7987770) with a larger z. Correct.

29 November 2026, the lab's guide (Claude), on the lab's server: `verification/guide_check.py`, written from the
definition and sharing no code with the other programs (for a fixed x the equation 1/y + 1/z = p/q is
(p y - q)(p z - q) = q^2, solved exactly through the divisors of q^2; every x with n/4 < x <= 3n/4 is tried, with one
sound pruning rule). Result for n = 3..2000 (log `verification/logs/guide_check.txt`): every n has a solution; ties
between two x only at n = 17 and 73; d = a(n) - floor(n/4) is 1, or 2 at 63 values of n, all of the form 8k + 1, except
at exactly ten n: 409 (d = 3), 769 (4), 1129 (4), 1201 (6), 1249 (3), 1321 (6), 1369 (10), 1609 (6), 1721 (5),
1849 (6), each with a single maximizing triple, e.g. (105, 3906, 7987770) at n = 409. The entry's own table
`b075245.txt` (fetched from oeis.org on 29 Nov 2026, SHA-256 b5a356c9...) agrees with this computation at every
n = 3..2000. So the table of the entry contradicts the entry's formula line and its comment of 2 Jul 2022 ("one larger
than a(n-1) and a(n+1)") at these ten n. The live entry is revision #31 of 10 Sep 2025. A257843 lists the n where the
lexicographically first solution differs from the one with the largest z (409 among them); it says nothing about the
formula.

## Verdict

complete — the refutation at n = 409 is a short human-checkable argument (read by the guide, numbers recomputed), and
the full count for n = 3..2000 now rests on two separately written exact searches (the repository's and the guide's)
that agree with each other and with the entry's own table. (13 Nov 2026: partial, when the full count had one search.)
