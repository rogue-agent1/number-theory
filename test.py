from number_theory import divisors, sigma, mobius, is_perfect, legendre_symbol, digit_sum, digital_root, collatz
assert divisors(12) == [1,2,3,4,6,12]
assert divisors(1) == [1]
assert sigma(12) == 28
assert mobius(1) == 1
assert mobius(6) == 1  # 2*3, even number of primes
assert mobius(4) == 0  # 2^2
assert is_perfect(6) and is_perfect(28)
assert not is_perfect(12)
assert legendre_symbol(2, 7) == 1  # 2 is QR mod 7 (3^2=9≡2)
assert digit_sum(123) == 6
assert digital_root(493) == 7
c = collatz(6)
assert c[0] == 6 and c[-1] == 1
print("number_theory tests passed")
