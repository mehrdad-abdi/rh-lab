import math

def next_Perfect_Square(num):
    """
    Find the next perfect square greater than the given number.
    
    Parameters:
    num (int): The number to find the next perfect square for.
    
    Returns:
    int: The next perfect square greater than num.
    """
    root = math.ceil(math.sqrt(num))
    return (root + 1) ** 2

# Check function to verify the correctness of the solution
def check():
    assert next_Perfect_Square(35) == 36
    assert next_Perfect_Square(6) == 9
    assert next_Perfect_Square(9) == 16
    print("All tests passed!")

check()
