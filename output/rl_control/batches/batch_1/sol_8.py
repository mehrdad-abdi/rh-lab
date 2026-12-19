def amicable_numbers_sum(n):
    def divisors_sum(x):
        return sum(i for i in range(1, x) if x % i == 0)
    amicable_sum = 0
    for i in range(1, n):
        if i == divisors_sum(divisors_sum(i)):
            amicable_sum += i
    return amicable_sum
