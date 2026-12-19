def amicable_numbers_sum(limit):
    def sum_of_proper_divisors(n):
        return sum(i for i in range(1, n) if n % i == 0)

    amicable_pairs = []
    for i in range(2, limit):
        j = sum_of_proper_divisors(i)
        if i != j and sum_of_proper_divisors(j) == i:
            amicable_pairs.append((i, j))

    return sum(i + j for i, j in amicable_pairs)
