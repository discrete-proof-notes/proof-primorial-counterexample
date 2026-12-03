"""Exact, standard-library certificate for the counterexample at index 24."""
from math import gcd, isqrt, prod

primes = [i for i in range(2, 90) if all(i % j for j in range(2, isqrt(i)+1))]
assert len(primes) == 24 and primes[-1] == 89
q = 1257139784013621979724469117329
p = 137
assert all(p % j for j in range(2, isqrt(p)+1))
P = prod(primes)
assert p*p+p+1 == 7*37*73
assert q+1 == prod(s for s in primes if s not in (7,37,73))
assert gcd(q, 6*46) == 1
inv = pow(46, -1, q)
z = (52*inv % q, 14*inv % q)


def mul(a, b):
    return ((a[0]*b[0]+3*a[1]*b[1]) % q, (a[0]*b[1]+a[1]*b[0]) % q)


def power(n):
    x, result = z, (1, 0)
    while n:
        if n % 2:
            result = mul(result, x)
        x = mul(x, x)
        n //= 2
    return result


assert (z[0]**2-3*z[1]**2) % q == 1 and power(q+1) == (1,0)
for s in primes:
    if (q+1) % s == 0:
        a,b = power((q+1)//s)
        assert gcd(q, a-1, b) == 1
m = p*p*q
assert (p*p+p+1)*(q+1) == P and gcd(m,P) == 1 and m < P-1
print(f"a(24) <= {m} < {P-1} = 89# - 1")
