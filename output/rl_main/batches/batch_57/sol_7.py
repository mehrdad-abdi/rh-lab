def amicable_numbers_sum(max_number):
    def sum_of_divisors(n):
        total = 1
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                total += i
                if i != n // i:
                    total += n // i
        return total

    total_sum = 0
    for a in range(1, max_number + 1):
        b = sum_of_divisors(a)
        if a == b and a != b:
            total_sum += a
    return total_sum
