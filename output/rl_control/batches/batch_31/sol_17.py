def odd_Equivalent(binary_str, num):
    def rotate_string(s):
        return s[1:] + s[0]
    
    count = 0
    for _ in range(num):
        if int(binary_str, 2) % 2 != 0:
            count += 1
        binary_str = rotate_string(binary_str)
    return count
