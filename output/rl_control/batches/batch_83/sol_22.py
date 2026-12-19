def amicable_numbers_sum(limit):
    def sum_of_divisors(n):
        """Calculate the sum of proper divisors of n."""
        divisors_sum = 1  # Start with 1 because 1 is always a divisor
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                divisors_sum += i
                if i != n // i:
                    divisors_sum += n // i
        return divisors_sum
    
    amicable_sum = 0
    for num in range(1, limit + 1):
        sum_div = sum_of_divisors(num)
        if sum_div != num and sum_of_divisors(sum_div) == num:
            amicable_sum += num
    return amicable_sum
