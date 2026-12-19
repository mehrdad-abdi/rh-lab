def amicable_numbers_sum(n):
    def sum_divisors(num):
        return sum([i for i in range(1, int(num**0.5) + 1) if num % i == 0]) + num
    def is_amicable(num):
        return sum_divisors(num) != num and num == sum_divisors(sum_divisors(num))
    
    amicable_sum = 0
    for i in range(2, n + 1):
        if is_amicable(i):
            amicable_sum += i
    return amicable_sum
