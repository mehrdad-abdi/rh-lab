def amicable_numbers_sum(limit):
    def sum_of_divisors(n):
        """Calculate the sum of proper divisors of n."""
        total_sum = 1
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                total_sum += i
                if i != n // i:
                    total_sum += n // i
        return total_sum
    
    amicable_numbers = []
    for num in range(1, limit + 1):
        sum_num = sum_of_divisors(num)
        if sum_num != num and sum_of_divisors(sum_num) == num:
            amicable_numbers.append(num)
    return sum(amicable_numbers)

# Check function with provided data points
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
