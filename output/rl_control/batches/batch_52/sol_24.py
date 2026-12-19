def odd_Equivalent(binary_str, rotations):
    def rotate_string(s):
        return s[1:] + s[0]
    
    count = 0
    original_str = binary_str
    
    for _ in range(rotations):
        if int(original_str, 2) % 2 != 0:
            count += 1
        original_str = rotate_string(original_str)
    
    return count
