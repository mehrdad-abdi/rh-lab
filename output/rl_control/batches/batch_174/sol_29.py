def remove_Occ(s, c):
    # Remove first occurrence of c
    first_occurrence = s.find(c)
    if first_occurrence != -1:
        s = s[:first_occurrence] + s[first_occurrence + 1:]
    
    # Remove last occurrence of c
    last_occurrence = s.rfind(c)
    if last_occurrence != -1:
        s = s[:last_occurrence] + s[last_occurrence + 1:]
    
    return s
