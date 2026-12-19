def amicable_numbers_sum(n):
    def proper_divisors(x):
        divisors = []
        for i in range(1, int(x**0.5) + 1):
            if x % i == 0:
                divisors.append(i)
                if i != x // i:
                    divisors.append(x // i)
        return sum(divisors)

    amicable_sum = 0
    for a in range(1, n):
        b = proper_divisors(a)
        if a != b and proper_divisors(b) == a:
            amicable_sum += a + b
    return amicable_sum
