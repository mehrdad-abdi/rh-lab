def odd_Equivalent(binary_string, rotations):
    original_length = len(binary_string)
    odd_count = 0
    
    for i in range(rotations):
        left = binary_string[i:]
        right = binary_string[:i]
        rotated_string = left + right
        if int(rotated_string, 2) % 2 != 0:
            odd_count += 1
            
    return odd_count
