def amicable_numbers_sum(max_number):
    """
    Calculate the sum of all amicable numbers up to and including max_number.
    
    An amicable pair consists of two numbers where the sum of the proper divisors of each number equals the other number.
    """
    def sum_of_divisors(n):
        """Calculate the sum of proper divisors of n."""
        divisors_sum = 1
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                divisors_sum += i
                if i != n // i:
                    divisors_sum += n // i
        return divisors_sum
    
    amicable_sum = 0
    for num in range(1, max_number + 1):
        partner = sum_of_divisors(num)
        if partner != num and sum_of_divisors(partner) == num:
            amicable_sum += num
    return amicable_sum

# Check function with provided data points
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
