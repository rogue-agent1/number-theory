#!/usr/bin/env python3
"""Number theory: GCD, modular arithmetic, primality, factorization."""
import math,random
def gcd(a,b):
    while b: a,b=b,a%b
    return a
def lcm(a,b): return a*b//gcd(a,b)
def extended_gcd(a,b):
    if b==0: return a,1,0
    g,x,y=extended_gcd(b,a%b); return g,y,x-a//b*y
def mod_inverse(a,m):
    g,x,_=extended_gcd(a,m)
    if g!=1: return None
    return x%m
def chinese_remainder(remainders,moduli):
    M=1
    for m in moduli: M*=m
    x=0
    for r,m in zip(remainders,moduli):
        Mi=M//m;yi=mod_inverse(Mi,m);x+=r*Mi*yi
    return x%M
def is_prime(n,k=20):
    if n<2: return False
    if n<4: return True
    if n%2==0: return False
    d,r=n-1,0
    while d%2==0: d//=2;r+=1
    for _ in range(k):
        a=random.randrange(2,n-1);x=pow(a,d,n)
        if x==1 or x==n-1: continue
        for _ in range(r-1):
            x=pow(x,2,n)
            if x==n-1: break
        else: return False
    return True
def factorize(n):
    factors=[]
    for p in range(2,int(n**0.5)+1):
        while n%p==0: factors.append(p);n//=p
    if n>1: factors.append(n)
    return factors
def euler_totient(n):
    result=n
    for p in set(factorize(n)): result-=result//p
    return result
if __name__=="__main__":
    assert gcd(48,18)==6;assert lcm(4,6)==12
    assert mod_inverse(3,7)==5
    assert chinese_remainder([2,3,1],[3,4,5])==11
    assert is_prime(104729);assert not is_prime(104730)
    assert factorize(360)==[2,2,2,3,3,5]
    assert euler_totient(12)==4
    print("Number theory OK")
