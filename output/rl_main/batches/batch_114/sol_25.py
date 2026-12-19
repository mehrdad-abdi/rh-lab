def amicable_numbers_sum(limit):
    def sum_of_divisors(n):
        divisors_sum = 1
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                divisors_sum += i
                if i != n // i:
                    divisors_sum += n // i
        return divisors_sum

    amicable_pairs = []
    for a in range(1, limit + 1):
        b = sum_of_divisors(a)
        if a != b and a == sum_of_divisors(b):
            amicable_pairs.append(a)
    return sum(amicable_pairs)
