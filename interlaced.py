"""Exact points for An interlaced digital sequence with bounded smooth discrepancy.

Python 3.8+ standard library. Developed with AI assistance.
"""
from fractions import Fraction
from itertools import product
from math import comb, isqrt


def streams(n, d, base):
    """Return the low-order coefficients of P_n(T+u) for u=0,...,2d-1."""
    if n < 0 or d < 1 or base < 2*d or any(base % p == 0 for p in range(2, isqrt(base)+1)):
        raise ValueError("Use n >= 0, dimension >= 1 and a prime base >= 2*dimension.")
    digits = []
    while n:
        n, digit = divmod(n, base)
        digits.append(digit)
    return [tuple(sum(comb(j, r) * digits[j] * pow(u, j-r, base)
                      for j in range(r, len(digits))) % base
                  for r in range(len(digits))) for u in range(2*d)]


def point(n, d=2, base=5):
    """The point x_n on [0,1)^d, as exact fractions, including negative indices."""
    c = streams(abs(n), d, base)
    out = []
    for i in range(d):
        a = 0
        for odd, even in zip(c[2*i], c[2*i+1]):
            a = (a*base + odd)*base + even
        x = Fraction(a, base**(2*len(c[2*i])))
        out.append(x if n >= 0 else (-x) % 1)
    return tuple(out)


def check_block(start_block=1, m=3, d=2, base=5):
    """Check every initial-digit shape of total depth m on one aligned block.

    Smaller depths follow by summing over the unrestricted extra digits.
    Intended for small m. Work grows at least as fast as base**m.
    """
    if m < 0 or start_block < 0:
        raise ValueError("Use nonnegative block parameters.")
    length = base**m
    rows = [streams(n, d, base) for n in range(start_block*length, (start_block+1)*length)]
    checked = 0
    for depths in product(range(m+1), repeat=2*d):
        if sum(depths) != m:
            continue
        keys = {tuple((digits+(0,)*m)[:r] for digits,r in zip(row,depths)) for row in rows}
        if len(keys) != length:
            raise ArithmeticError(f"Duplicate digit prescription at {depths}")
        checked += 1
    return checked


if __name__ == "__main__":
    for n in range(6):
        print(n, *(str(x) for x in point(n)))
    print("Digit shapes checked:", check_block())
