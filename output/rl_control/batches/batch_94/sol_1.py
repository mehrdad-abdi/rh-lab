def odd_Equivalent(binary_string, rotations):
    count = 0
    for _ in range(rotations):
        # Rotate the binary string to the left by one position
        binary_string = binary_string[1:] + binary_string[0]
        if int(binary_string, 2) % 2 != 0:
            count += 1
    return count

# Check function to verify the correctness of the solution
def check_solution():
    assert odd_Equivalent("011001",6) == 3
    assert odd_Equivalent("11011",5) == 4
    assert odd_Equivalent("1010",4) == 2
    print("All tests passed!")

# Run the check function
check_solution()
