def differ_At_One_Bit_Pos(num1, num2):
    # XOR the numbers to find the positions where they differ
    xor_result = num1 ^ num2
    # Count the number of set bits in the XOR result
    count = bin(xor_result).count('1')
    # If the count is exactly 1, then the numbers differ at one bit position
    return count == 1

# Check function to verify the correctness of the solution
def check_solution():
    assert differ_At_One_Bit_Pos(13, 9) == True
    assert differ_At_One_Bit_Pos(15, 8) == False
    assert differ_At_One_Bit_Pos(2, 4) == False
    assert differ_At_One_Bit_Pos(2, 3) == True
    assert differ_At_One_Bit_Pos(5, 1) == True
    assert differ_At_One_Bit_Pos(1, 5) == True
    print("All tests passed!")

# Run the check function to verify the solution
check_solution()
