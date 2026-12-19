def amicable_numbers_sum(n):
    sum_amicable = 0
    for a in range(1, n + 1):
        div_sum_a = sum(divisor for divisor in range(1, a) if a % divisor == 0)
        if a == div_sum_a:
            continue
        div_sum_b = sum(divisor for divisor in range(1, b) if b % divisor == 0)
        if a == div_sum_b and a != b:
            sum_amicable += a + b
    return sum_amicable
