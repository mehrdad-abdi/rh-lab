def odd_Equivalent(binary_str, rotations):
    count = 0
    for _ in range(rotations):
        # Rotate the binary string to the right by one position
        binary_str = binary_str[-1] + binary_str[:-1]
        # Check if the resulting string has an odd number of '1's
        if binary_str.count('1') % 2 != 0:
            count += 1
    return count

# Check function to verify the correctness of the solution
def check():
    assert odd_Equivalent("011001",6) == 3
    assert odd_Equivalent("11011",5) == 4
    assert odd_Equivalent("1010",4) == 2
    print("All tests passed!")

check()
