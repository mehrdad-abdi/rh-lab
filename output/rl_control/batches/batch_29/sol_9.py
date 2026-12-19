def sum(a, b):
    sum_divisors = 0
    min_num = min(a, b)
    for i in range(1, min_num + 1):
        if a % i == 0 and b % i == 0:
            sum_divisors += i
    return sum_divisors
