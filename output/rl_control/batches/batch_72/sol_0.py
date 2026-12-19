def differ_At_One_Bit_Pos(num1, num2):
    """
    Check if two numbers differ at exactly one bit position.
    
    Args:
    num1 (int): First number to compare.
    num2 (int): Second number to compare.
    
    Returns:
    bool: True if the numbers differ at exactly one bit position, False otherwise.
    """
    # XOR the two numbers to find the bits that differ
    xor_result = num1 ^ num2
    # Count the number of set bits in the XOR result
    count = bin(xor_result).count('1')
    # If there is exactly one set bit, return True, otherwise False
    return count == 1

# Check function with provided data points
def check_solution():
    assert differ_At_One_Bit_Pos(13, 9) == True
    assert differ_At_One_Bit_Pos(15, 8) == False
    assert differ_At_One_Bit_Pos(2, 4) == False
    assert differ_At_One_Bit_Pos(2, 3) == True
    assert differ_At_One_Bit_Pos(5, 1) == True
    assert differ_At_One_Bit_Pos(1, 5) == True
    print("All test cases passed.")

check_solution()
