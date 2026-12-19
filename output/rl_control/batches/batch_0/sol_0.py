def sum(x, y):
    common_divisors = [i for i in range(1, min(x, y) + 1) if x % i == 0 and y % i == 0]
    return sum(common_divisors)
