def amicable_numbers_sum(n):
    def sum_of_divisors(x):
        divisors = 1
        for i in range(2, int(x**0.5) + 1):
            if x % i == 0:
                divisors += i
                if i != x // i:
                    divisors += x // i
        return divisors

    total_sum = 0
    for a in range(1, n + 1):
        b = sum_of_divisors(a)
        if a == b:
            continue
        if sum_of_divisors(b) == a:
            total_sum += a
    return total_sum
