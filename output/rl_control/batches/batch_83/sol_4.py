import math

def next_Perfect_Square(n):
    # Calculate the square root of n and round it up to the nearest whole number
    root = math.ceil(math.sqrt(n))
    # Square the rounded-up root to get the next perfect square
    return root ** 2

# Check function to verify the correctness of the solution
def check():
    assert next_Perfect_Square(35) == 36, "Test case 1 failed"
    assert next_Perfect_Square(6) == 9, "Test case 2 failed"
    assert next_Perfect_Square(9) == 16, "Test case 3 failed"
    print("All test cases passed!")

# Run the check function to verify the solution
check()
