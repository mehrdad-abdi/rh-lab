def odd_Equivalent(binary_string, rotations):
    # Convert the binary string to an integer
    num = int(binary_string, 2)
    count = 0
    
    # Rotate the number and check if the result is odd
    for _ in range(rotations):
        num = ((num << 1) | (num >> (len(binary_string) - 1))) & (2 ** len(binary_string) - 1)
        if num % 2 != 0:
            count += 1
            
    return count

# Test cases
assert odd_Equivalent("011001", 6) == 3
assert odd_Equivalent("11011", 5) == 4
assert odd_Equivalent("1010", 4) == 2
