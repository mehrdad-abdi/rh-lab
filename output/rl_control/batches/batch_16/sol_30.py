def remove_Occ(s, c):
    # Remove the first occurrence of c from the string s
    if c in s:
        s = s.replace(c, '', 1)
    
    # Remove the last occurrence of c from the string s
    if c in s:
        s = s.replace(c, '', 1)
    
    return s
