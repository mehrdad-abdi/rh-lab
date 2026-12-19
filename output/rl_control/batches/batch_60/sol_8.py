def remove_Occ(s, char):
    # Remove the first occurrence of char
    if s.startswith(char):
        s = s[1:]
    
    # Remove the last occurrence of char
    if s.endswith(char):
        s = s[:-1]
    
    return s
