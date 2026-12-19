import math

def bell_number(n):
    if n == 0:
        return 1
    bell_numbers = [0] * (n + 1)
    bell_numbers[0] = 1
    for i in range(1, n + 1):
        bell_numbers[i] = 0
        for j in range(i):
            bell_numbers[i] += bell_numbers[j] * math.comb(i - 1, j)
    return bell_numbers[n]
