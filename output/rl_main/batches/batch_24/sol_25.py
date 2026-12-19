def amicable_numbers_sum(n):
    def sum_of_divisors(x):
        """Calculate the sum of proper divisors of a number."""
        sum_div = 0
        for i in range(1, x):
            if x % i == 0:
                sum_div += i
        return sum_div

    sum_amicable = 0
    for i in range(1, n + 1):
        if sum_of_divisors(i) != i:
            sum_amicable += i
    return sum_amicable
