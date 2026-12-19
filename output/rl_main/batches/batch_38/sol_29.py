def amicable_numbers_sum(n):
    def sum_of_divisors(x):
        divisors_sum = 1
        for i in range(2, int(x**0.5) + 1):
            if x % i == 0:
                divisors_sum += i
                if i != x // i:
                    divisors_sum += x // i
        return divisors_sum

    amicable_pairs = []
    for a in range(1, n + 1):
        b = sum_of_divisors(a)
        if a != b and a == sum_of_divisors(b):
            amicable_pairs.append(a)
    return sum(amicable_pairs)
