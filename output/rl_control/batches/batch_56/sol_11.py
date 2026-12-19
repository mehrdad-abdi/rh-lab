def sum(x, y):
    divisors_sum = 0
    for i in range(1, min(x, y) + 1):
        if x % i == 0 and y % i == 0:
            divisors_sum += i
    return divisors_sum
