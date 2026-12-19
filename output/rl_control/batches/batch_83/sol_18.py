def amicable_numbers_sum(limit):
    def sum_of_divisors(n):
        """Calculate the sum of proper divisors of n."""
        return sum([i for i in range(1, int(n**0.5) + 1) if n % i == 0 and i != n // i])

    amicable_sum = 0
    for num in range(2, limit + 1):
        friend = sum_of_divisors(num)
        if friend != num and sum_of_divisors(friend) == num:
            amicable_sum += num + friend
    return amicable_sum
