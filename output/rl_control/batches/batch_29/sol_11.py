def sum(num1, num2):
    """
    Find the sum of common divisors of two numbers.
    
    Args:
    num1 (int): The first number.
    num2 (int): The second number.
    
    Returns:
    int: The sum of common divisors of num1 and num2.
    """
    common_divisors = set()
    for i in range(1, min(num1, num2) + 1):
        if num1 % i == 0 and num2 % i == 0:
            common_divisors.add(i)
    return sum(common_divisors)
