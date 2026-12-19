def amicable_numbers_sum(limit):
    def get_divisors(n):
        divisors = set()
        for i in range(1, int(n**0.5) + 1):
            if n % i == 0:
                divisors.add(i)
                divisors.add(n // i)
        return divisors

    amicable_sum = 0
    for num in range(1, limit + 1):
        divisors = get_divisors(num)
        if sum(divisors) == num and num != sum(divisors):
            amicable_sum += num
    return amicable_sum

# Check function with provided data points
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
