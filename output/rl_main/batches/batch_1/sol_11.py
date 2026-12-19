def amicable_numbers_sum(n):
    def divisors_sum(num):
        return sum(i for i in range(1, num) if num % i == 0)

    amicable_pairs = []
    for i in range(1, n):
        j = divisors_sum(i)
        if i == divisors_sum(j) and i != j:
            amicable_pairs.append(i)
    return sum(amicable_pairs)
