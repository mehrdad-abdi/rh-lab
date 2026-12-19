from math import factorial

def bell_number(n):
    bell = [0] * (n + 1)
    bell[0] = 1
    for i in range(1, n + 1):
        for j in range(i):
            bell[i] += bell[j] * factorial(i - 1 - j) // (i - j)
    return bell[n]
