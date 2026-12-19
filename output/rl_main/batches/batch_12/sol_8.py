def bell_number(n):
    bell = [0] * (n + 1)
    bell[0] = 1
    for i in range(1, n + 1):
        bell[i] = 0
        for j in range(i):
            bell[i] += bell[j] * binomial_coefficient(i - 1, j)
    return bell[n]

def binomial_coefficient(n, k):
    if k == 0:
        return 1
    return (n * binomial_coefficient(n - 1, k - 1)) // k
