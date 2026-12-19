def move_num(s):
    num_start = s.index('1') if '1' in s else -1
    if num_start == -1:
        return s  # No numbers found, return the original string
    
    num_str = s[num_start:]
    s = s[:num_start]
    
    # Append the number string to the end
    return s + num_str
