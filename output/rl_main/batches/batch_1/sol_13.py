def amicable_numbers_sum(limit):
    def is_amicable(a, b):
        return sum(d for d in range(1, b) if b % d == 0) == a

    def get_amicable_pairs(limit):
        return [(i, j) for i in range(1, limit) for j in range(i + 1, limit) if is_amicable(i, j)]

    return sum(a + b for a, b in get_amicable_pairs(limit))
