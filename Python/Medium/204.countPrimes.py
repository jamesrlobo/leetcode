# 204. Count Primes
# https://leetcode.com/problems/count-primes/description/
# Beats: 7.84%
def countPrimes(self, n: int) -> int:
    if n == 0 or n == 1:
        return 0
    is_prime = [True] * (n+1)
    is_prime[0] = is_prime[1] = False

    p=2
    while p*p <= n:
        if is_prime[p]:
            for multiple in range(p*p, n+1, p):
                is_prime[multiple] = False
        p+=1
    output = 0
    for i in range(2, n):
        if is_prime[i]:
            output += 1
    return output
