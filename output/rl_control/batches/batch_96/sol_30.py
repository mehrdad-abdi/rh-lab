import math

def next_Perfect_Square(num):
    """
    Find the next perfect square greater than the given number.
    
    Args:
    num (int): The number to find the next perfect square for.
    
    Returns:
    int: The next perfect square greater than num.
    """
    root = math.ceil(math.sqrt(num))
    return (root + 1) ** 2

# Check function to verify the correctness of the solution
def check_function():
    test_cases = [(35, 36), (6, 9), (9, 16), (123, 144)]
    all_passed = True
    for num, expected in test_cases:
        result = next_Perfect_Square(num)
        if result != expected:
            print(f"Test failed for input {num}. Expected {expected}, got {result}.")
            all_passed = False
    if all_passed:
        print("All test cases passed!")

check_function()
