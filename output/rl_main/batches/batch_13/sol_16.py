def amicable_numbers_sum(n):
    def sum_divisors(x):
        return sum([i for i in range(1, x) if x % i == 0])
    
    total_sum = 0
    for num in range(1, n + 1):
        div_sum = sum_divisors(num)
        if num != div_sum and num == sum_divisors(div_sum):
            total_sum += num
    return total_sum
