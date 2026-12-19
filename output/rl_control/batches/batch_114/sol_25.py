def amicable_numbers_sum(limit):
    """
    Calculate the sum of all amicable numbers up to the given limit.
    
    An amicable pair consists of two different numbers, a and b, for which the sum of
    the proper divisors of a equals b, and the sum of the proper divisors of b equals a.
    
    Parameters:
    limit (int): The upper limit to find amicable numbers.
    
    Returns:
    int: The sum of all amicable numbers up to the limit.
    """
    def sum_of_divisors(n):
        """Calculate the sum of proper divisors of a number."""
        divisors_sum = 1  # 1 is a divisor for all positive integers
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                divisors_sum += i
                if i != n // i:
                    divisors_sum += n // i
        return divisors_sum
    
    total_sum = 0
    for num in range(1, limit + 1):
        div_sum = sum_of_divisors(num)
        if div_sum > num and sum_of_divisors(div_sum) == num:
            total_sum += num
    return total_sum

# Check function with provided data points
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
