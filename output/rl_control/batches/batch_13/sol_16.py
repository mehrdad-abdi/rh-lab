def amicable_numbers_sum(n):
    def sum_divisors(num):
        return sum([i for i in range(1, num) if num % i == 0])
    
    amicable_sum = 0
    for i in range(1, n+1):
        div_sum_i = sum_divisors(i)
        div_sum_j = sum_divisors(div_sum_i)
        if i != div_sum_i and i == div_sum_j:
            amicable_sum += i
    return amicable_sum
