def amicable_numbers_sum(n):
    def divisors_sum(num):
        return sum(i for i in range(1, num) if num % i == 0)

    amicable_pairs = set()
    for i in range(1, n + 1):
        if i in amicable_pairs:
            continue
        div_sum_i = divisors_sum(i)
        div_sum_j = divisors_sum(div_sum_i)
        if i == div_sum_j and i != div_sum_i:
            amicable_pairs.add(i)
            amicable_pairs.add(div_sum_i)
    return sum(amicable_pairs)
