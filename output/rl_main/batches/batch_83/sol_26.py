import math

def count_divisors(num):
    count = 0
    for i in range(1, int(math.sqrt(num)) + 1):
        if num % i == 0:
            count += 1
            if i != num // i:
                count += 1
    return count % 2 == 0
