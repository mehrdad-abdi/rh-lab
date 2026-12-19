def remove_Occ(s, c):
    # First occurrence
    index1 = s.find(c)
    if index1 != -1:
        s = s[:index1] + s[index1+1:]
    
    # Second occurrence
    index2 = s.rfind(c)
    if index2 != -1:
        s = s[:index2] + s[index2+1:]
    
    return s
