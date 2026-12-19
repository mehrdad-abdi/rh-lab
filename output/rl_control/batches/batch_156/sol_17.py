def odd_Equivalent(binary_str, rotations):
    # Convert the binary string to an integer
    num = int(binary_str, 2)
    odd_count = 0
    
    # Rotate the number for the given number of times
    for _ in range(rotations):
        # Rotate the number by shifting its bits to the left by one position
        num = (num << 1) & 0xFFFFFFFF
        # Check if the rotated number is odd
        if num % 2 != 0:
            odd_count += 1
    
    return odd_count

# Test cases
assert odd_Equivalent("011001", 6) == 3
assert odd_Equivalent("11011", 5) == 4
assert odd_Equivalent("1010", 4) == 2
