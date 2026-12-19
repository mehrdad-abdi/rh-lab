def remove_Occ(s, c):
    # Find the first occurrence of the character and remove it
    first_occurrence = s.find(c)
    if first_occurrence != -1:
        s = s[:first_occurrence] + s[first_occurrence + 1:]
    
    # Find the last occurrence of the character and remove it
    last_occurrence = s.rfind(c)
    if last_occurrence != -1:
        s = s[:last_occurrence] + s[last_occurrence + 1:]
    
    return s
