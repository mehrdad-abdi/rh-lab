def sum(n1, n2):
    common_divisors_sum = 0
    for divisor in range(1, min(n1, n2) + 1):
        if n1 % divisor == 0 and n2 % divisor == 0:
            common_divisors_sum += divisor
    return common_divisors_sum

assert sum(10,15) == 6
assert sum(100,150) == 93
assert sum(4,6) == 3
