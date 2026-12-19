def sum(num1, num2):
    """
    Calculate the sum of common divisors of two given numbers.

    :param num1: First number
    :param num2: Second number
    :return: Sum of common divisors
    """
    sum_common_divisors = 0
    for i in range(1, min(num1, num2) + 1):
        if num1 % i == 0 and num2 % i == 0:
            sum_common_divisors += i
    return sum_common_divisors

# Check function with provided data points
assert sum(10, 15) == 6
assert sum(100, 150) == 93
assert sum(4, 6) == 3
