def remove_Occ(s, ch):
    # Remove the first occurrence of ch from s
    first_index = s.find(ch)
    if first_index != -1:
        s = s[:first_index] + s[first_index+1:]
    
    # Remove the last occurrence of ch from s
    last_index = s.rfind(ch)
    if last_index != -1:
        s = s[:last_index] + s[last_index+1:]
    
    return s
