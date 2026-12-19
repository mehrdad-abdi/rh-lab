def amicable_numbers_sum(limit):
    def sum_of_divisors(n):
        """Calculate the sum of proper divisors of n."""
        total = 1
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                total += i
                if i != n // i:
                    total += n // i
        return total
    
    def is_amicable(n):
        """Check if n is an amicable number."""
        return sum_of_divisors(n) != n and sum_of_divisors(sum_of_divisors(n)) == n
    
    amicable_sum = 0
    for num in range(1, limit + 1):
        if is_amicable(num):
            amicable_sum += num
    return amicable_sum

# Check function with provided data points
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
