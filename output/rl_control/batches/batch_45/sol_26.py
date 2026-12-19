import math

def count_divisors(number):
    count = 0
    for i in range(1, int(math.sqrt(number)) + 1):
        if number % i == 0:
            count += 1
            if i != number // i:
                count += 1
    return count % 2 == 0

# Test cases
assert count_divisors(10) == True
assert count_divisors(100) == False
assert count_divisors(125) == True
