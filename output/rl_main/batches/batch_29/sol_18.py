import math

def count_divisors(n):
    divisors_count = 0
    for i in range(1, int(math.sqrt(n)) + 1):
        if n % i == 0:
            if i == n // i:
                divisors_count += 1
            else:
                divisors_count += 2
    return divisors_count % 2 == 0
