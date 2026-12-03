# A counterexample to the primorial lower bound in A401384

[Original question / 原题](https://oeis.org/A401384)

Proof note for Antti Karttunen, 3 December 2026.

Let f(m) count the distinct prime divisors of σ(m) which do not divide m. Let a(n) be the first m with f(m)=n. The proposed lower bound a(n)≥p_n#−1 fails at n=24. [Original observation](https://oeis.org/A401384) · [Definition of f](https://oeis.org/A401379) · [Primorial bound](https://oeis.org/A057588)

Put P=89#, the product of the first 24 primes. Take

    q = 1,257,139,784,013,621,979,724,469,117,329 ,
    m = 137² q = 23,595,256,606,151,670,937,448,560,863,148,001 .

Since 137²+137+1=18,907=7·37·73 and q+1=P/18,907, primality of q implies σ(m)=P. Both primes dividing m exceed 89. Thus f(m)=24. Moreover

    P−1 = 23,768,741,896,345,550,770,650,537,601,358,309 > m ≥ a(24).

This witness does not require knowledge of the exact first occurrence.

**Short primality certificate.** Work in (Z/qZ)[u]/(u²−3), set z=(7+u)/(7−u)=(52+14u)/46, and let E=q+1. Its norm is one. Repeated squaring verifies z^E=1. For every prime s dividing E, write z^(E/s)=A+Bu and check gcd(q,A−1,B)=1. The companion program verifies these identities with exact integers and factors E completely as the product of the primes ≤89 other than 7,37,73.

For any prime l dividing q the reduction of z consequently has exact order E. As l divides neither 6 nor 46, the quadratic algebra modulo l is either a split pair of finite fields or the field of order l². Its norm-one group has order l−1 in the split case and l+1 in the field case. Hence q+1≤l+1, forcing l=q. This proves the required primality.

**Existence of first occurrences.** More generally every finite set S of primes occurs as the set of prime divisors of σ(m) coprime to m for a squarefree m. By Dirichlet's theorem choose a prime r>max(S∪{3}) congruent to −1 modulo the product of S. Start a set T with r. For each p in T adjoin to T the prime divisors of p+1 outside S. Repeat until stable. Every introduced prime is ≤r: for odd p the divisors of the even integer p+1 are ≤p when p≥3, and for 2 only 3 is introduced. Thus T is finite and disjoint from S. Setting m=∏_{p∈T}p gives σ(m)=∏_{p∈T}(p+1). Its prime factors outside T belong to S by closure, and every member of S divides r+1. The case S empty also follows with m=1. Taking arbitrarily large r yields infinitely many such squarefree m for each fixed S.

Prepared with AI assistance for independent review.


## Reproduce

- `python batch2-primorial-check.py`
