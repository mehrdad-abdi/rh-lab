def amicable_numbers_sum(limit):
    total_sum = 0
    for a in range(1, limit + 1):
        sum_b = 0
        for b in range(1, a):
            if a % b == 0:
                sum_b += b
        if a != sum_b and sum_b == a:
            total_sum += a
    return total_sum
