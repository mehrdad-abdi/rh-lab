def sum(a, b):
    common_divisors_sum = 0
    for i in range(1, min(a, b) + 1):
        if a % i == 0 and b % i == 0:
            common_divisors_sum += i
    return common_divisors_sum
