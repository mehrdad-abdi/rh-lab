def odd_Equivalent(binary_str, rotations):
    count = 0
    original_str = binary_str
    for _ in range(rotations):
        # Rotate the string to the left by 1 bit
        binary_str = binary_str[1:] + binary_str[0]
        # Check if the number of 1s is odd
        count += binary_str.count('1') % 2
    return count

# Check function to verify the correctness of the solution
def check_function():
    assert odd_Equivalent("011001", 6) == 3
    assert odd_Equivalent("11011", 5) == 4
    assert odd_Equivalent("1010", 4) == 2
    print("All test cases passed.")

check_function()
