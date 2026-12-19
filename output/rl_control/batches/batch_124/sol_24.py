def remove_Occ(s, c):
    # Remove the first occurrence
    index_first = s.find(c)
    if index_first != -1:
        s = s[:index_first] + s[index_first+1:]
    
    # Remove the last occurrence
    index_last = s.rfind(c)
    if index_last != -1:
        s = s[:index_last] + s[index_last+1:]
    
    return s
