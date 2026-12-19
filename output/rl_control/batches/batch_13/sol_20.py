def amicable_numbers_sum(n):
    def sum_divisors(num):
        return sum([i for i in range(1, num) if num % i == 0])
    
    def is_amicable(a, b):
        return sum_divisors(a) == b and sum_divisors(b) == a
    
    amicable_sum = 0
    for a in range(1, n):
        for b in range(a + 1, n):
            if is_amicable(a, b):
                amicable_sum += a + b
    return amicable_sum
