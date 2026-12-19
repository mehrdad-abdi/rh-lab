def amicable_numbers_sum(n):
    def sum_divisors(x):
        total = 1
        for i in range(2, int(x**0.5) + 1):
            if x % i == 0:
                total += i
                if i != x // i:
                    total += x // i
        return total

    total_sum = 0
    for a in range(1, n + 1):
        b = sum_divisors(a)
        if a == b and a != b:  # Avoid counting a number as its own divisor
            total_sum += a
    return total_sum
