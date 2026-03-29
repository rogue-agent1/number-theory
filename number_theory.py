#!/usr/bin/env python3
"""Number theory utilities. Zero dependencies."""
import math

def divisors(n):
    divs = []
    for i in range(1, int(math.isqrt(n)) + 1):
        if n % i == 0:
            divs.append(i)
            if i != n // i: divs.append(n // i)
    return sorted(divs)

def sigma(n, k=1):
    """Sum of k-th powers of divisors."""
    return sum(d**k for d in divisors(n))

def mobius(n):
    if n == 1: return 1
    d = 2; factors = 0
    temp = n
    while d * d <= temp:
        if temp % d == 0:
            temp //= d; factors += 1
            if temp % d == 0: return 0
        d += 1
    if temp > 1: factors += 1
    return 1 if factors % 2 == 0 else -1

def is_perfect(n): return sigma(n, 1) == 2 * n
def is_abundant(n): return sigma(n, 1) > 2 * n
def is_deficient(n): return sigma(n, 1) < 2 * n

def legendre_symbol(a, p):
    if a % p == 0: return 0
    ls = pow(a, (p-1)//2, p)
    return -1 if ls == p - 1 else ls

def digit_sum(n):
    return sum(int(d) for d in str(abs(n)))

def digital_root(n):
    n = abs(n)
    if n == 0: return 0
    return 1 + (n - 1) % 9

def collatz(n):
    seq = [n]
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        seq.append(n)
    return seq

if __name__ == "__main__":
    print(f"Divisors of 60: {divisors(60)}")
    print(f"Collatz(27): {len(collatz(27))} steps")
