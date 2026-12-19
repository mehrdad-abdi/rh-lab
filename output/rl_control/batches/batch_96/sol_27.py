import math

def next_Perfect_Square(n):
    """
    Find the next perfect square greater than the given number.
    
    :param n: Integer, the number to find the next perfect square for.
    :return: Integer, the next perfect square greater than n.
    """
    root = math.ceil(math.sqrt(n))
    return (root + 1) ** 2

# Check function to verify the correctness of the solution
def check_function():
    test_cases = [(35, 36), (6, 9), (9, 16)]
    all_passed = True
    for n, expected in test_cases:
        result = next_Perfect_Square(n)
        if result != expected:
            print(f"Test failed for input {n}. Expected {expected}, got {result}.")
            all_passed = False
    if all_passed:
        print("All test cases passed successfully.")

check_function()
