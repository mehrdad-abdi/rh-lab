def amicable_numbers_sum(n):
    def sum_divisors(x):
        return sum(i for i in range(1, x) if x % i == 0)
    
    amicable_numbers = []
    for a in range(1, n):
        b = sum_divisors(a)
        if a == sum_divisors(b) and a != b:
            amicable_numbers.append(a)
    
    return sum(amicable_numbers)
