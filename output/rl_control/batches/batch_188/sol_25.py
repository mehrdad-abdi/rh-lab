def last_Digit(n):
    """
    Return the last digit of a given number.
    
    :param n: Integer
    :return: Integer, the last digit of n
    """
    return abs(n) % 10

# Check function with provided data points
assert last_Digit(123) == 3
assert last_Digit(25) == 5
assert last_Digit(30) == 0
