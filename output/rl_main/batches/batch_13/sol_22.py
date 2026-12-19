def amicable_numbers_sum(n):
    def sum_of_divisors(x):
        return sum(i for i in range(1, x) if x % i == 0)

    total = 0
    for a in range(1, n):
        b = sum_of_divisors(a)
        if a != b and a == sum_of_divisors(b):
            total += a
    return total
