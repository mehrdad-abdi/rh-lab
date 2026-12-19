def bell_number(n):
    if n == 0:
        return 1
    bell = [0] * (n + 1)
    bell[0] = 1
    for i in range(1, n + 1):
        bell[i] = sum(bell[j - 1] * C(i, j) for j in range(1, i + 1))
    return bell[n]

def C(n, k):
    if k > n:
        return 0
    if k == 0 or k == n:
        return 1
    return C(n - 1, k - 1) + C(n - 1, k)
