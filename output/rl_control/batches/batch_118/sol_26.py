def odd_Equivalent(binary_string, rotations):
    """
    Calculates the number of numbers with an odd value when rotating a binary string the given number of times.
    
    Args:
    binary_string (str): The binary string to rotate.
    rotations (int): The number of rotations to perform.
    
    Returns:
    int: The count of numbers with an odd value after the rotations.
    """
    count = 0
    for _ in range(rotations):
        # Rotate the binary string by one position to the left
        binary_string = binary_string[1:] + binary_string[0]
        # Check if the rotated string represents an odd number
        if int(binary_string, 2) % 2 != 0:
            count += 1
    return count

# Check function to verify the correctness of the solution
def check():
    assert odd_Equivalent("011001", 6) == 3, "Test case 1 failed"
    assert odd_Equivalent("11011", 5) == 4, "Test case 2 failed"
    assert odd_Equivalent("1010", 4) == 2, "Test case 3 failed"
    print("All test cases passed!")

check()
