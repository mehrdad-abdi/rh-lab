def bell_number(n):
    bell = [0] * (n + 1)
    bell[0] = 1
    for i in range(1, n + 1):
        for j in range(i):
            bell[i] += bell[j] * binomial_coefficient(i - 1, j)
    return bell[n]

def binomial_coefficient(n, k):
    if k > n - k:
        k = n - k
    result = 1
    for i in range(k):
        result = result * (n - i)
        result = result // (i + 1)
    return result
