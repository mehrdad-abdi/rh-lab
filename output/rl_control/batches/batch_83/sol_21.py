from sympy import isprime

def amicable_numbers_sum(n):
    def sum_of_proper_divisors(num):
        divisors_sum = 1  # 1 is always a divisor
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                divisors_sum += i
                if i != num // i:
                    divisors_sum += num // i
        return divisors_sum

    amicable_sum = 0
    for i in range(1, n + 1):
        if sum_of_proper_divisors(i) != i and isprime(sum_of_proper_divisors(i)):
            amicable_sum += i
    return amicable_sum

# Test cases
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
