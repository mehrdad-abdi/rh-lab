def amicable_numbers_sum(n):
    """
    Calculate the sum of all amicable numbers up to n.

    An amicable number is a number for which the sum of its proper divisors (excluding itself) is equal to the other number.
    
    :param n: The upper limit to search for amicable numbers.
    :return: The sum of all amicable numbers up to n.
    """
    def sum_of_divisors(num):
        """Calculate the sum of proper divisors of a given number."""
        divisors_sum = 1  # Start with 1 because 1 is a proper divisor for every number
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                divisors_sum += i
                if i != num // i:
                    divisors_sum += num // i
        return divisors_sum
    
    amicable_sum = 0
    for num in range(1, n + 1):
        if sum_of_divisors(num) == num:
            amicable_sum += num
    return amicable_sum

# Check function with provided data points
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
