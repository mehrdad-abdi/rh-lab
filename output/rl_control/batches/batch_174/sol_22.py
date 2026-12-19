def sum(a, b):
    # Find all divisors of a
    divisors_a = [i for i in range(1, a + 1) if a % i == 0]
    # Find all divisors of b
    divisors_b = [i for i in range(1, b + 1) if b % i == 0]
    # Find the common divisors
    common_divisors = list(set(divisors_a) & set(divisors_b))
    # Calculate the sum of common divisors
    return sum(common_divisors)

# Test cases
assert sum(10,15) == 6
assert sum(100,150) == 93
assert sum(4,6) == 3
