def remove_Occ(s, c):
    # Remove first occurrence
    first_occurrence = s.find(c)
    if first_occurrence != -1:
        s = s[:first_occurrence] + s[first_occurrence + 1:]
    
    # Remove last occurrence
    last_occurrence = s.rfind(c)
    if last_occurrence != -1:
        s = s[:last_occurrence] + s[last_occurrence + 1:]
    
    return s
