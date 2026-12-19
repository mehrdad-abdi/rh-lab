def remove_Occ(s, char):
    first_index = s.find(char)
    last_index = s.rfind(char)
    
    if first_index != -1:
        s = s[:first_index] + s[first_index + 1:]
    if last_index != -1:
        s = s[:last_index] + s[last_index + 1:]
    
    return s
