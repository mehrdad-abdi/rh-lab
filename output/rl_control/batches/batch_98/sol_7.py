import math

def is_octagonal(n):
    """
    Calculate the nth octagonal number.
    
    An octagonal number is given by the formula:
    O_n = 3n^2 - 2n
    """
    return 3 * n**2 - 2 * n

# Check function to verify the correctness of the solution
def check_function():
    assert is_octagonal(5) == 65
    assert is_octagonal(10) == 280
    assert is_octagonal(15) == 645
    print("All test cases passed!")

check_function()
