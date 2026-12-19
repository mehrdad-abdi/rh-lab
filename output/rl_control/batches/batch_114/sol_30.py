def amicable_numbers_sum(limit):
    def sum_of_divisors(n):
        """Calculate the sum of proper divisors of n."""
        divisors_sum = 1  # 1 is a proper divisor for all n > 1
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                divisors_sum += i
                if i != n // i:
                    divisors_sum += n // i
        return divisors_sum

    amicable_numbers = set()
    for num in range(2, limit + 1):
        other_num = sum_of_divisors(num)
        if num == sum_of_divisors(other_num) and num != other_num:
            amicable_numbers.add(num)
            amicable_numbers.add(other_num)

    return sum(amicable_numbers)

# Check function with provided data points
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
