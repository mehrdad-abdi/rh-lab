def bell_number(n):
    if n == 0:
        return 1
    bell = [0] * (n + 1)
    bell[0] = 1
    for i in range(1, n + 1):
        for j in range(i):
            bell[i] += bell[j] * binomial_coefficient(i - 1, j)
    return bell[n]

def binomial_coefficient(n, k):
    if k == 0:
        return 1
    result = 1
    for i in range(1, k + 1):
        result *= (n - i + 1) // i
    return result
