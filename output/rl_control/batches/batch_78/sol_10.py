def amicable_numbers_sum(limit):
    def sum_of_divisors(n):
        divisors_sum = 1  # 1 is a divisor of every number
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                divisors_sum += i
                if i != n // i:
                    divisors_sum += n // i
        return divisors_sum

    sum_of_amicable_numbers = 0
    for num in range(2, limit + 1):
        if num == sum_of_divisors(sum_of_divisors(num)):
            sum_of_amicable_numbers += num
    return sum_of_amicable_numbers

# Test cases
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
