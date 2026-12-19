def count_divisors(n):
    count = 0
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            count += 1
            if i != n // i:
                count += 1
    return count % 2 == 0

assert count_divisors(10)  # Output: True
assert not count_divisors(100)  # Output: False
assert count_divisors(125)  # Output: True
