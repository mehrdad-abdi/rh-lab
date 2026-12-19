def remove_Occ(s, c):
    # Remove first occurrence of character
    index1 = s.find(c)
    if index1 != -1:
        s = s[:index1] + s[index1+1:]
    
    # Remove last occurrence of character
    index2 = s.rfind(c)
    if index2 != -1:
        s = s[:index2] + s[index2+1:]
    
    return s
