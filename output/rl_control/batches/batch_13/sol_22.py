def amicable_numbers_sum(n):
    def sum_of_divisors(num):
        """Calculate the sum of proper divisors of a number."""
        return sum(i for i in range(1, num) if num % i == 0)

    amicable_pairs = []
    for i in range(2, n + 1):
        if sum_of_divisors(i) != i:
            j = sum_of_divisors(i)
            if sum_of_divisors(j) == i:
                amicable_pairs.append((i, j))

    return sum(x + y for x, y in amicable_pairs)
