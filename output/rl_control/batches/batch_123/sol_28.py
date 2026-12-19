def sum(n, m):
    common_divisors = []
    for i in range(1, min(n, m) + 1):
        if n % i == 0 and m % i == 0:
            common_divisors.append(i)
    return sum(common_divisors)

# Test cases
assert sum(10, 15) == 6
assert sum(100, 150) == 93
assert sum(4, 6) == 3
