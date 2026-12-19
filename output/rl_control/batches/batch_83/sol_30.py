def count_divisors(num):
    count = 0
    for i in range(1, int(num**0.5) + 1):
        if num % i == 0:
            count += 1
            if i != num // i:
                count += 1
    return count % 2 == 0

# Test cases
assert count_divisors(10) == True
assert not count_divisors(100) == True
assert count_divisors(125) == True
