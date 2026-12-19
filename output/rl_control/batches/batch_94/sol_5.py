def odd_Equivalent(binary_string, rotations):
    """
    Rotate the binary string to the right by the given number of times
    and count how many of the resulting strings have an odd number of '1's.
    
    :param binary_string: String representing a binary number.
    :param rotations: Integer representing the number of right rotations.
    :return: Integer count of strings with an odd number of '1's after rotations.
    """
    count = 0
    for _ in range(rotations):
        binary_string = binary_string[-1] + binary_string[:-1]
        count += sum(int(bit) for bit in binary_string) % 2
    return count

# Check function to verify the correctness of the solution
def check_solution():
    assert odd_Equivalent("011001", 6) == 3, "Test case 1 failed"
    assert odd_Equivalent("11011", 5) == 4, "Test case 2 failed"
    assert odd_Equivalent("1010", 4) == 2, "Test case 3 failed"
    print("All test cases passed!")

check_solution()
