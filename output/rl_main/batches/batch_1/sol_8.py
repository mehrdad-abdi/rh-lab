def amicable_numbers_sum(n):
    def divisors_sum(num):
        return sum(i for i in range(1, num) if num % i == 0)
    
    amicable_sum = 0
    for a in range(1, n):
        b = divisors_sum(a)
        if a == divisors_sum(b) and a != b:
            amicable_sum += a + b
    return amicable_sum
