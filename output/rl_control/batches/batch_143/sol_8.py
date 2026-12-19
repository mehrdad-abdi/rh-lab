def sum(x, y):
    common_divisors = 0
    for i in range(1, min(x, y) + 1):
        if x % i == 0 and y % i == 0:
            common_divisors += i
    return common_divisors

# Check function with provided data points
assert sum(10,15) == 6
assert sum(100,150) == 93
assert sum(4,6) == 3
