def amicable_numbers_sum(limit):
    def sum_of_divisors(n):
        total = 1
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                total += i
                if i != n // i:
                    total += n // i
        return total

    sum_amicable = 0
    for a in range(1, limit + 1):
        b = sum_of_divisors(a)
        if a != b and a == sum_of_divisors(b):
            sum_amicable += a
    return sum_amicable
