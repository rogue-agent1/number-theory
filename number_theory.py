#!/usr/bin/env python3
"""Number theory — Euler totient, Mobius, Legendre, factorization."""
import sys, math

def factorize(n):
    factors = {}
    d = 2
    while d*d <= n:
        while n % d == 0: factors[d] = factors.get(d,0)+1; n //= d
        d += 1
    if n > 1: factors[n] = factors.get(n,0)+1
    return factors

def euler_totient(n):
    result = n
    for p in factorize(n): result = result * (p-1) // p
    return result

def mobius(n):
    f = factorize(n)
    if any(v > 1 for v in f.values()): return 0
    return 1 if len(f) % 2 == 0 else -1

def legendre(a, p):
    if a % p == 0: return 0
    r = pow(a, (p-1)//2, p)
    return -1 if r == p-1 else r

def is_primitive_root(g, p):
    phi = p - 1; f = factorize(phi)
    return all(pow(g, phi//q, p) != 1 for q in f)

def cli():
    if len(sys.argv) < 3:
        print("Usage: number_theory <cmd> <n> [args]"); print("  factor|totient|mobius|legendre|primroot"); sys.exit(1)
    cmd, n = sys.argv[1], int(sys.argv[2])
    if cmd == "factor": print(f"{n} = {factorize(n)}")
    elif cmd == "totient": print(f"φ({n}) = {euler_totient(n)}")
    elif cmd == "mobius": print(f"μ({n}) = {mobius(n)}")
    elif cmd == "legendre": p = int(sys.argv[3]); print(f"({n}/{p}) = {legendre(n,p)}")
    elif cmd == "primroot":
        for g in range(2, n):
            if is_primitive_root(g, n): print(f"Smallest primitive root mod {n}: {g}"); break

if __name__ == "__main__": cli()
