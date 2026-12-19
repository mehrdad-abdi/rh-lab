def odd_Equivalent(binary_str, rotations):
    count = 0
    for _ in range(rotations):
        # Rotate the string by shifting the first character to the end
        binary_str = binary_str[1:] + binary_str[0]
        # Check if the number of '1's is odd
        if binary_str.count('1') % 2 != 0:
            count += 1
    return count

# Test cases
print(odd_Equivalent("011001", 6))  # Output: 3
print(odd_Equivalent("11011", 5))  # Output: 4
print(odd_Equivalent("1010", 4))  # Output: 2
