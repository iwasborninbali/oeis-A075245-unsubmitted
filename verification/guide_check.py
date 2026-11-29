#!/usr/bin/env python3
"""The guide's own check of A075245 for n = 3..2000 (29 Nov 2026), written from the definition; it shares no code with
programs/ or verification/check.py.

For each n: all triples 0 < x < y < z with 4/n = 1/x + 1/y + 1/z that attain the largest z, found exactly.
Method: for a fixed x write 4/n - 1/x = p/q in lowest terms (p > 0). Then 1/y + 1/z = p/q is the same as
(p y - q)(p z - q) = q^2, so the solutions with y < z are y = (d + q)/p, z = (q^2/d + q)/p for the divisors d < q of
q^2 with d = -q (mod p). For this x the largest z belongs to the smallest such d with y > x. Every x with
n/4 < x <= 3n/4 is tried (x < y < z forces 1/x < 4/n < 3/x); an x is skipped only when even d = 1 could not reach
the best z found so far, z <= (q^2 + q)/p.
Then: a(n) = the x of the largest z (all such x are reported when there is a tie), d(n) = a(n) - floor(n/4), and the
comparison with a b-file given as the first argument (lines "n a(n)"), if any.
"""
import sys
from math import gcd

def factor(m):
    f = {}; d = 2
    while d * d <= m:
        while m % d == 0: f[d] = f.get(d, 0) + 1; m //= d
        d += 1
    if m > 1: f[m] = f.get(m, 0) + 1
    return f
def divisors_sq(q):
    divs = [1]
    for pr, e in factor(q).items():
        divs = [d * pr ** k for d in divs for k in range(2 * e + 1)]
    return sorted(divs)

def best(n):
    top = 0; arg = []
    for x in range(n // 4 + 1, 3 * n // 4 + 1):
        p, q = 4 * x - n, n * x
        if p <= 0: continue
        g = gcd(p, q); p //= g; q //= g
        if (q * q + q) // p < top: continue
        for d in divisors_sq(q):
            if d >= q: break
            if (d + q) % p: continue
            y = (d + q) // p; z = (q * q // d + q) // p
            assert (q * q // d + q) % p == 0 and 4 * x * y * z == n * (x * y + y * z + x * z)
            if y <= x: continue
            if z > top: top, arg = z, [(x, y, z)]
            elif z == top: arg.append((x, y, z))
            break                                         # larger d gives smaller z for this x
    return top, arg

bfile = {}
if len(sys.argv) > 1:
    for line in open(sys.argv[1]):
        t = line.split()
        if len(t) >= 2 and t[0].isdigit(): bfile[int(t[0])] = int(t[1])
rows = {}; nosol = []; ties = []; fails = []; d2 = []
for n in range(3, 2001):
    top, arg = best(n)
    if not arg: nosol.append(n); continue
    xs = sorted({t[0] for t in arg})
    if len(xs) > 1: ties.append((n, arg))
    a = xs[0]; d = a - n // 4; rows[n] = a
    if d == 2: d2.append(n)
    if not (d == 1 or (d == 2 and n % 8 == 1)): fails.append((n, d, arg))
print("n without a solution:", nosol)
print("n with two maximizing x (the least is taken):", [(n, [t[0] for t in arg]) for n, arg in ties])
print("n with d = 2:", len(d2), "of them not of the form 8k+1:", [n for n in d2 if n % 8 != 1])
print("failures of 'a(n) = floor(n/4) + d, d = 1, or d = 2 for some n = 8k+1':")
for n, d, arg in fails: print(f"  n = {n}: d = {d}, maximizing triples {arg}")
if bfile:
    diff = [(n, rows.get(n), bfile.get(n)) for n in range(3, 2001) if rows.get(n) != bfile.get(n)]
    print(f"b-file: {len(bfile)} lines; differences from this computation for n = 3..2000: {diff}")
print("DONE")
