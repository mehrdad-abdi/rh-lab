import math

def sum(n, m):
    total_sum = 0
    for i in range(1, min(n, m) + 1):
        if n % i == 0 and m % i == 0:
            total_sum += i
    return total_sum
