def amicable_numbers_sum(n):
    def sum_of_divisors(num):
        """Calculate the sum of proper divisors of a number."""
        return sum([i for i in range(1, num) if num % i == 0])

    amicable_sums = {i: sum_of_divisors(i) for i in range(1, n + 1)}
    amicable_pairs = [(i, amicable_sums[i]) for i in amicable_sums if amicable_sums[amicable_sums[i]] == i]
    return sum(sum_pair for _, sum_pair in amicable_pairs)

# Test cases
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
