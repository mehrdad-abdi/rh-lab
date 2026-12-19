def amicable_numbers_sum(limit):
    def sum_of_divisors(n):
        return sum([i for i in range(1, n) if n % i == 0])
    
    amicable_sum = 0
    for num in range(1, limit + 1):
        if num == sum_of_divisors(sum_of_divisors(num)):
            amicable_sum += num
    return amicable_sum
