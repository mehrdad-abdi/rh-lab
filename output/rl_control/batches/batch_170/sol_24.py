import math

def next_Perfect_Square(num):
    """
    Find the next perfect square greater than the given number.
    
    :param num: int - The number to find the next perfect square for.
    :return: int - The next perfect square greater than num.
    """
    root = math.ceil(math.sqrt(num))
    return (root + 1) ** 2

# Check function to verify the correctness of the solution
def check_solution():
    assert next_Perfect_Square(35) == 36
    assert next_Perfect_Square(6) == 9
    assert next_Perfect_Square(9) == 16
    assert next_Perfect_Square(1) == 4
    assert next_Perfect_Square(0) == 1
    print("All test cases passed!")

check_solution()
