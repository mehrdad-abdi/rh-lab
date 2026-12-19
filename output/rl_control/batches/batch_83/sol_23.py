def amicable_numbers_sum(limit):
    def get_divisors(n):
        divisors = set()
        for i in range(1, int(n**0.5) + 1):
            if n % i == 0:
                divisors.add(i)
                if i != n // i:
                    divisors.add(n // i)
        return divisors

    sum_of_amicable = 0
    for num in range(1, limit + 1):
        divs = get_divisors(num)
        sum_divs = sum(divs)
        if sum_divs != num and sum_divs in divs:
            sum_of_amicable += num
    return sum_of_amicable

# Check function with provided data points
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
