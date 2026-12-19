def amicable_numbers_sum(n):
    def sum_of_divisors(x):
        sum_div = 0
        for i in range(1, x):
            if x % i == 0:
                sum_div += i
        return sum_div
    
    total_sum = 0
    for a in range(1, n + 1):
        b = sum_of_divisors(a)
        if a != b and a == sum_of_divisors(b):
            total_sum += a
    return total_sum
