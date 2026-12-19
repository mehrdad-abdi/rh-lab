import math

def count_divisors(n):
    count = 0
    for i in range(1, int(math.sqrt(n)) + 1):
        if n % i == 0:
            count += 2
    if math.sqrt(n) * math.sqrt(n) == n:
        count -= 1
    return count % 2 == 0
