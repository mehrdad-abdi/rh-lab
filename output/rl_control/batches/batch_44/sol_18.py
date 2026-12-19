def sum(a, b):
    if a < b:
        a, b = b, a
    common_divisors = [i for i in range(1, min(a, b) + 1) if a % i == 0 and b % i == 0]
    return sum(common_divisors)
