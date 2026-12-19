def sum(a, b):
    divisors_a = [i for i in range(1, a + 1) if a % i == 0]
    divisors_b = [i for i in range(1, b + 1) if b % i == 0]
    common_divisors = [i for i in divisors_a if i in divisors_b]
    return sum(common_divisors)
