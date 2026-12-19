def amicable_numbers_sum(n):
    sum = 0
    for i in range(1, n + 1):
        divisors_sum = sum([j for j in range(1, i) if i % j == 0])
        if divisors_sum != i and divisors_sum == sum([k for k in range(1, divisors_sum) if divisors_sum % k == 0]):
            sum += i
    return sum
