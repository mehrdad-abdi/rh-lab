def differ_At_One_Bit_Pos(num1, num2):
    # XOR the two numbers to get a number with bits set only at positions where num1 and num2 differ
    xor_result = num1 ^ num2
    
    # Count the number of set bits in the xor_result
    # If there's exactly one set bit, it means the numbers differ at one bit position
    return bin(xor_result).count('1') == 1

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
