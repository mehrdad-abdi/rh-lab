def sum(num1, num2):
    """
    Calculate the sum of common divisors of two numbers.

    Parameters:
    num1 (int): The first number.
    num2 (int): The second number.

    Returns:
    int: The sum of common divisors of num1 and num2.
    """
    common_divisors = set()
    # Loop through all numbers from 1 to the minimum of num1 and num2
    for i in range(1, min(num1, num2) + 1):
        # Check if i is a divisor of both num1 and num2
        if num1 % i == 0 and num2 % i == 0:
            common_divisors.add(i)
    # Calculate and return the sum of common divisors
    return sum(common_divisors)

# Check function with provided data points
assert sum(10, 15) == 6
assert sum(100, 150) == 93
assert sum(4, 6) == 3
