def odd_Equivalent(binary_string, rotations):
    def rotate_string(s):
        return s[1:] + s[0]
    
    count = 0
    current_string = binary_string
    
    for _ in range(rotations):
        current_string = rotate_string(current_string)
        if int(current_string, 2) % 2 != 0:
            count += 1
            
    return count

# Test cases
assert odd_Equivalent("011001",6) == 3
assert odd_Equivalent("11011",5) == 4
assert odd_Equivalent("1010",4) == 2
