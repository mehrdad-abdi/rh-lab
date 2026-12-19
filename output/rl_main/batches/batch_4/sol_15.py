import math

def bell_number(n):
    # Base case: Bell number of 0 is 1
    if n == 0:
        return 1
    # Calculate the Bell number using the recurrence relation
    bell = [1] * (n + 1)
    for i in range(1, n + 1):
        for j in range(i):
            bell[i] += bell[j] * math.comb(i - 1, j)
    return bell[n]
