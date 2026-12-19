def amicable_numbers_sum(n):
    def sum_divisors(num):
        return sum(i for i in range(1, num) if num % i == 0)

    total_sum = 0
    for a in range(1, n + 1):
        b = sum_divisors(a)
        if a != b and a == sum_divisors(b):
            total_sum += a
    return total_sum
