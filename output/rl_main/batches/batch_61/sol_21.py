def amicable_numbers_sum(n):
    sum_ = 0
    for num in range(1, n + 1):
        divisors_sum = sum(i for i in range(1, num) if num % i == 0)
        if num == divisors_sum:
            continue
        divisors_sum_b = sum(i for i in range(1, divisors_sum) if divisors_sum % i == 0)
        if num == divisors_sum_b:
            sum_ += num
    return sum_
