def differ_At_One_Bit_Pos(x, y):
    """
    Check if two numbers differ at exactly one bit position.
    
    Parameters:
    x (int): First number.
    y (int): Second number.
    
    Returns:
    bool: True if the numbers differ at exactly one bit position, False otherwise.
    """
    xor_result = x ^ y
    return xor_result & (xor_result - 1) == 0

# Check function to verify the correctness of the solution
def check_function():
    assert differ_At_One_Bit_Pos(13, 9) == True, "Test case 1 failed"
    assert differ_At_One_Bit_Pos(15, 8) == False, "Test case 2 failed"
    assert differ_At_One_Bit_Pos(2, 4) == False, "Test case 3 failed"
    assert differ_At_One_Bit_Pos(2, 3) == True, "Test case 4 failed"
    assert differ_At_One_Bit_Pos(5, 1) == True, "Test case 5 failed"
    assert differ_At_One_Bit_Pos(1, 5) == True, "Test case 6 failed"
    print("All test cases passed!")

# Run the check function to verify the solution
check_function()
