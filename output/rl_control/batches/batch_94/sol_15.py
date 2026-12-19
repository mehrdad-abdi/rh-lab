def sum(a, b):
    common_divisors = []
    min_n = min(a, b)
    for i in range(1, min_n + 1):
        if a % i == 0 and b % i == 0:
            common_divisors.append(i)
    return sum(common_divisors)

# Test cases
assert sum(10, 15) == 6
assert sum(100, 150) == 93
assert sum(4, 6) == 3
