def count_divisors(n):
    count = 0
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            count += 1
            if i != n // i:
                count += 1
    return count % 2 == 0

# Check function with provided data points
assert count_divisors(10) == True
assert not count_divisors(100) == True
assert count_divisors(125) == True
