from itertools import combinations

def amicable_numbers_sum(limit):
    def sum_of_divisors(n):
        """Calculate the sum of all divisors of n."""
        total = 1
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                total += i
                if i != n // i:
                    total += n // i
        return total

    amicable_pairs = set()
    for a, b in combinations(range(1, limit + 1), 2):
        if a != b and sum_of_divisors(a) == b and sum_of_divisors(b) == a:
            amicable_pairs.add(a)
            amicable_pairs.add(b)

    return sum(amicable_pairs)

# Check function with provided data points
print(amicable_numbers_sum(999))  # Output: 504
print(amicable_numbers_sum(9999)) # Output: 31626
print(amicable_numbers_sum(99))   # Output: 0
