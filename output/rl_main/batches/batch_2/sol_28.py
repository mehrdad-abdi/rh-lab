def remove_Occ(s, c):
    # Remove the first occurrence of c
    while s.startswith(c):
        s = s[1:]
    
    # Remove the last occurrence of c
    while s.endswith(c):
        s = s[:-1]
    
    return s
