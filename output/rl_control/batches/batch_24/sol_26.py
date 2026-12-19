def amicable_numbers_sum(n):
    def sum_divisors(num):
        """Return the sum of the proper divisors of num."""
        return sum(i for i in range(1, num) if num % i == 0)

    sum_amicable = 0
    for a in range(1, n):
        b = sum_divisors(a)
        if a != b and sum_divisors(b) == a:
            sum_amicable += a + b
    return sum_amicable
