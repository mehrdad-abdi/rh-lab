def amicable_numbers_sum(limit):
    def is_amicable(n):
        sum_of_divisors = 1
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                sum_of_divisors += i
                if i != n // i:
                    sum_of_divisors += n // i
        return sum_of_divisors == n and sum_of_divisors != n

    sum_of_amicable_numbers = 0
    for num in range(2, limit + 1):
        if is_amicable(num):
            sum_of_amicable_numbers += num
    return sum_of_amicable_numbers

# Check function with provided data points
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
