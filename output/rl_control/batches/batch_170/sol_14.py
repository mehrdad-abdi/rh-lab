def differ_At_One_Bit_Pos(num1, num2):
    # XOR the two numbers
    xor_result = num1 ^ num2
    # Check if the result has only one bit set to 1 (i.e., exactly one bit position differs)
    return xor_result & (xor_result - 1) == 0

# Check function to verify the correctness of the solution
def check_solution():
    assert differ_At_One_Bit_Pos(13, 9) == True
    assert differ_At_One_Bit_Pos(15, 8) == False
    assert differ_At_One_Bit_Pos(2, 4) == False
    assert differ_At_One_Bit_Pos(2, 3) == True
    assert differ_At_One_Bit_Pos(5, 1) == True
    assert differ_At_One_Bit_Pos(1, 5) == True
    print("All test cases passed.")

# Run the check function
check_solution()
