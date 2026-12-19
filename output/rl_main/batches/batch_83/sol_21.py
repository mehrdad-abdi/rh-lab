from itertools import combinations

def amicable_numbers_sum(limit):
    def sum_of_divisors(n):
        total = 1
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                total += i
                if i != n // i:
                    total += n // i
        return total

    total_sum = 0
    for a, b in combinations(range(1, limit + 1), 2):
        if a != b and sum_of_divisors(a) == b and sum_of_divisors(b) == a:
            total_sum += a
    return total_sum
