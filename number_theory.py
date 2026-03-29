#!/usr/bin/env python3
"""number_theory - Number theory utilities (GCD, modular arithmetic, Chinese remainder)."""
import sys

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def lcm(a, b):
    return a * b // gcd(a, b)

def extended_gcd(a, b):
    if a == 0:
        return b, 0, 1
    g, x, y = extended_gcd(b % a, a)
    return g, y - (b // a) * x, x

def mod_inverse(a, m):
    g, x, _ = extended_gcd(a % m, m)
    if g != 1:
        raise ValueError(f"No inverse: gcd({a},{m})={g}")
    return x % m

def mod_pow(base, exp, mod):
    result = 1
    base %= mod
    while exp > 0:
        if exp & 1:
            result = result * base % mod
        exp >>= 1
        base = base * base % mod
    return result

def chinese_remainder(remainders, moduli):
    N = 1
    for m in moduli:
        N *= m
    x = 0
    for r, m in zip(remainders, moduli):
        Ni = N // m
        x += r * Ni * mod_inverse(Ni, m)
    return x % N

def euler_totient(n):
    result = n
    p = 2
    while p * p <= n:
        if n % p == 0:
            while n % p == 0:
                n //= p
            result -= result // p
        p += 1
    if n > 1:
        result -= result // n
    return result

def test():
    assert gcd(12, 8) == 4
    assert lcm(12, 8) == 24
    assert mod_inverse(3, 7) == 5  # 3*5=15≡1(mod 7)
    assert mod_pow(2, 10, 1000) == 24  # 1024 % 1000
    # CRT: x≡2(mod3), x≡3(mod5), x≡2(mod7) => x=23
    assert chinese_remainder([2, 3, 2], [3, 5, 7]) == 23
    assert euler_totient(10) == 4  # {1,3,7,9}
    assert euler_totient(1) == 1
    g, x, y = extended_gcd(35, 15)
    assert g == 5
    assert 35*x + 15*y == 5
    print("OK: number_theory")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        test()
    else:
        print("Usage: number_theory.py test")
