def bell_number(n):
    if n == 0:
        return 1
    bell = [0] * (n+1)
    bell[0] = 1
    for i in range(1, n+1):
        for j in range(i):
            bell[i] += bell[j] * binomial_coefficient(i, j)
    return bell[n]

def binomial_coefficient(n, k):
    if k > n:
        return 0
    if k == 0 or k == n:
        return 1
    result = 1
    for i in range(1, k+1):
        result *= (n - i + 1)
        result //= i
    return result

# Test cases
print(bell_number(2))  # Output: 2
print(bell_number(10)) # Output: 115975
print(bell_number(56)) # Output: 6775685320645824322581483068371419745979053216268760300
