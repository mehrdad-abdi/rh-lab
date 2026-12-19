def sum(a, b):
    """
    Calculate the sum of common divisors of two given numbers.

    Args:
    a (int): The first number.
    b (int): The second number.

    Returns:
    int: The sum of common divisors of a and b.
    """
    common_divisors_sum = 0
    min_num = min(a, b)
    for i in range(1, min_num + 1):
        if a % i == 0 and b % i == 0:
            common_divisors_sum += i
    return common_divisors_sum

# Test cases
assert sum(10, 15) == 6
assert sum(100, 150) == 93
assert sum(4, 6) == 3
