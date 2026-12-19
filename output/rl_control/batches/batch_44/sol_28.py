def odd_Equivalent(binary_string, rotation_count):
    result = 0
    for i in range(rotation_count):
        # Left rotate the binary string
        left_rotate = binary_string[1:] + binary_string[0]
        # Check if the rotated string has an odd count of 1s
        if binary_string.count('1') % 2 != 0:
            result += 1
        binary_string = left_rotate
    return result
