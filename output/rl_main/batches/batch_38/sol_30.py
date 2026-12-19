def amicable_numbers_sum(n):
    amicable_pairs = []
    for a in range(1, n+1):
        sum_a = sum([i for i in range(1, a) if a % i == 0])
        if a != sum_a and sum_a not in amicable_pairs:
            amicable_pairs.append(a)
            amicable_pairs.append(sum_a)
    return sum(amicable_pairs)
