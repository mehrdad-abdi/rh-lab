def amicable_numbers_sum(n):
    def is_amicable(a, b):
        return sum(d for d in range(1, b) if b % d == 0) == a

    def get_amicable_pairs(limit):
        pairs = []
        for a in range(2, limit + 1):
            b = sum(d for d in range(1, a) if a % d == 0)
            if b < a and is_amicable(a, b):
                pairs.append((a, b))
        return pairs

    return sum(a + b for a, b in get_amicable_pairs(n))
