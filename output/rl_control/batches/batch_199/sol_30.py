def remove_Occ(s, c):
    # Find the first occurrence of the character
    index_first = s.find(c)
    if index_first != -1:
        s = s[:index_first] + s[index_first+1:]
    
    # Find the last occurrence of the character
    index_last = s.rfind(c)
    if index_last != -1:
        s = s[:index_last] + s[index_last+1:]
    
    return s
