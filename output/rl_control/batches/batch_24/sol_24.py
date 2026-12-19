def amicable_numbers_sum(n):
    def sum_of_divisors(x):
        return sum([i for i in range(1, x) if x % i == 0])

    amicable_numbers = []
    for i in range(1, n):
        if i == sum_of_divisors(sum_of_divisors(i)):
            amicable_numbers.append(i)

    return sum(amicable_numbers)
