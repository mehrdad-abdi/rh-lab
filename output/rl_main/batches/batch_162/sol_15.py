def amicable_numbers_sum(n):
    def sum_of_divisors(x):
        total = 1
        for i in range(2, int(x**0.5) + 1):
            if x % i == 0:
                total += i
                if i != x // i:
                    total += x // i
        return total

    amicable_pairs = []
    for a in range(1, n + 1):
        b = sum_of_divisors(a)
        if a != b and a == sum_of_divisors(b):
            amicable_pairs.append(a)
    return sum(amicable_pairs)
