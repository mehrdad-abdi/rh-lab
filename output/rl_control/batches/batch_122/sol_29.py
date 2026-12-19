def differ_At_One_Bit_Pos(num1, num2):
    """
    Check if two numbers differ at exactly one bit position.

    Args:
    num1 (int): First number to compare.
    num2 (int): Second number to compare.

    Returns:
    bool: True if the numbers differ at exactly one bit position, False otherwise.
    """
    # XOR the two numbers to get a number with bits set at positions where num1 and num2 differ
    xor_result = num1 ^ num2
    
    # Check if the result has exactly one bit set (1)
    return xor_result & (xor_result - 1) == 0

# Check function to verify the correctness of the solution
def check_function():
    test_cases = [
        (13, 9, True),
        (15, 8, False),
        (2, 4, False),
        (2, 3, True),
        (5, 1, True),
        (1, 5, True)
    ]
    
    all_passed = True
    for num1, num2, expected in test_cases:
        result = differ_At_One_Bit_Pos(num1, num2)
        if result != expected:
            print(f"Test failed for {num1} and {num2}. Expected {expected}, got {result}.")
            all_passed = False
    
    if all_passed:
        print("All test cases passed!")

check_function()
