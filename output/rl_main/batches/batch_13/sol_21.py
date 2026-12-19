from math import sqrt

def amicable_numbers_sum(limit):
    def is_amicable(num):
        divisors_sum = sum(d for d in range(1, int(sqrt(num)) + 1) if num % d == 0)
        return divisors_sum != num and num == divisors_sum

    amicable_numbers = [n for n in range(1, limit) if is_amicable(n)]
    return sum(amicable_numbers)
