def amicable_numbers_sum(limit):
    def sum_of_divisors(n):
        """Calculate the sum of proper divisors of n."""
        return sum(i for i in range(1, n) if n % i == 0)
    
    total_sum = 0
    for num in range(2, limit):
        sum_div = sum_of_divisors(num)
        if sum_div > num and num == sum_of_divisors(sum_div):
            total_sum += num
    return total_sum
