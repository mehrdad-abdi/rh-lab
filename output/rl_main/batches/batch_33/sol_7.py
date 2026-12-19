from math import factorial

def bell_number(n):
    b = [0] * (n+1)
    b[0] = 1
    for i in range(1, n+1):
        for j in range(i):
            b[i] += b[j] * factorial(i-j-1)
    return b[n]
