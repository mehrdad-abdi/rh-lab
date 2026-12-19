def odd_Equivalent(s, n):
    # Function to rotate the string
    def rotate(s):
        return s[-1] + s[:-1]
    
    # Initial count of odd numbers
    odd_count = 0
    
    # Perform rotations and check if the resulting string has an odd number of 1s
    for _ in range(n):
        if s.count('1') % 2 != 0:
            odd_count += 1
        s = rotate(s)
    
    return odd_count
