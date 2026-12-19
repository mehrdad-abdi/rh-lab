import math

def bell_number(n):
    """
    Calculate the number of ways to partition a set of Bell numbers.
    """
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    elif n == 2:
        return 2
    elif n == 3:
        return 5
    elif n == 4:
        return 15
    else:
        b = [0] * (n + 1)
        b[0] = 1
        for i in range(1, n + 1):
            b[i] = 0
            for j in range(i):
                b[i] += b[j] * math.comb(i - 1, j)
        return b[n]
