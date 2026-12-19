def bell_number(n):
    if n == 0:
        return 1
    b = [0] * (n + 1)
    b[0] = 1
    for i in range(1, n + 1):
        for j in range(i):
            b[i] += b[j] * binomial_coefficient(i - 1, j)
    return b[n]

def binomial_coefficient(n, k):
    if k > n:
        return 0
    if k == 0 or k == n:
        return 1
    return binomial_coefficient(n - 1, k - 1) + binomial_coefficient(n - 1, k)
