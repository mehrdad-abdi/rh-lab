def odd_Equivalent(binary_str, rotations):
    """
    This function takes a binary string and the number of rotations as input.
    It then rotates the string the specified number of times and counts how many of the rotated strings
    have an odd number of 1s.
    
    Args:
    binary_str (str): The binary string to rotate.
    rotations (int): The number of times to rotate the string.
    
    Returns:
    int: The count of rotated strings with an odd number of 1s.
    """
    count = 0
    for _ in range(rotations):
        # Rotate the string by shifting all characters one position to the left
        binary_str = binary_str[1:] + binary_str[0]
        # Count the number of 1s in the rotated string
        ones_count = binary_str.count('1')
        # If the number of 1s is odd, increment the count
        if ones_count % 2 != 0:
            count += 1
    return count

# Check function to verify the correctness of the solution
def check_function():
    assert odd_Equivalent("011001", 6) == 3, "Test case 1 failed"
    assert odd_Equivalent("11011", 5) == 4, "Test case 2 failed"
    assert odd_Equivalent("1010", 4) == 2, "Test case 3 failed"
    print("All test cases passed!")

# Run the check function to verify the solution
check_function()
