def differ_At_One_Bit_Pos(num1, num2):
    """
    Checks if two numbers differ at exactly one bit position.

    Args:
    num1 (int): First number.
    num2 (int): Second number.

    Returns:
    bool: True if the numbers differ at exactly one bit position, False otherwise.
    """
    # XOR the two numbers to find the bits where they differ
    xor_result = num1 ^ num2
    # Count the number of set bits (1s) in the XOR result
    count_set_bits = bin(xor_result).count('1')
    # If the count is exactly one, the numbers differ at one bit position
    return count_set_bits == 1

# Check function to verify the correctness of the solution
def check_solution():
    assert differ_At_One_Bit_Pos(13, 9) == True
    assert differ_At_One_Bit_Pos(15, 8) == False
    assert differ_At_One_Bit_Pos(2, 4) == False
    assert differ_At_One_Bit_Pos(2, 3) == True
    assert differ_At_One_Bit_Pos(5, 1) == True
    assert differ_At_One_Bit_Pos(1, 5) == True
    print("All test cases passed!")

# Run the check function
check_solution()
