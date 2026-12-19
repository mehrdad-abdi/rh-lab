def amicable_numbers_sum(n):
    sum_divisors = lambda x: sum([i for i in range(1, x) if x % i == 0])
    amicable_numbers = []
    for i in range(1, n + 1):
        if sum_divisors(i) == sum_divisors(sum_divisors(i)):
            amicable_numbers.append(i)
    return sum(amicable_numbers)
