def amicable_numbers_sum(num):
    def sum_of_divisors(n):
        """Calculate the sum of proper divisors of a number."""
        sum_div = 1
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                sum_div += i
                if i != n // i:
                    sum_div += n // i
        return sum_div
    
    amicable_sum = 0
    for a in range(2, num):
        b = sum_of_divisors(a)
        if a != b and sum_of_divisors(b) == a:
            amicable_sum += a + b
    return amicable_sum
