def amicable_numbers_sum(limit):
    def sum_of_divisors(n):
        return sum(i for i in range(1, n) if n % i == 0)

    def is_amicable(a, b):
        return sum_of_divisors(a) == b and sum_of_divisors(b) == a

    amicable_sum = 0
    for a in range(1, limit):
        for b in range(a + 1, limit):
            if is_amicable(a, b):
                amicable_sum += a
    return amicable_sum
