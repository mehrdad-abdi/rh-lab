def amicable_numbers_sum(n):
    def get_divisors(num):
        divisors = []
        for i in range(1, int(num**0.5) + 1):
            if num % i == 0:
                divisors.append(i)
                if i != num // i:
                    divisors.append(num // i)
        return divisors

    total_sum = 0
    for a in range(1, n + 1):
        b = sum(get_divisors(a))
        if a != b and a == sum(get_divisors(b)):
            total_sum += a
    return total_sum
