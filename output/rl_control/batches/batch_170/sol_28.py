import math

def next_Perfect_Square(number):
    """
    Find the next perfect square greater than the given number.

    :param number: Integer
    :return: Integer, the next perfect square greater than the given number
    """
    root = math.ceil(math.sqrt(number))
    return (root + 1) ** 2

# Check function to verify the correctness of the solution
def check():
    assert next_Perfect_Square(35) == 36
    assert next_Perfect_Square(6) == 9
    assert next_Perfect_Square(9) == 16
    print("All test cases passed!")

check()
