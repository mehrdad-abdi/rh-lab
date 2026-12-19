def amicable_numbers_sum(limit):
    def sum_of_divisors(n):
        return sum([i for i in range(1, int(n**0.5) + 1) if n % i == 0])

    def is_amicable(a, b):
        return sum_of_divisors(a) == b and sum_of_divisors(b) == a

    sum_amicable = 0
    for a in range(1, limit):
        for b in range(a + 1, limit):
            if is_amicable(a, b):
                sum_amicable += a + b
    return sum_amicable

# Check function with provided data points
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
