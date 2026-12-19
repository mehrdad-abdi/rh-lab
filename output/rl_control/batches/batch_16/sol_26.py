def remove_Occ(s, c):
    # First occurrence of the character
    first_index = s.find(c)
    if first_index != -1:
        s = s[:first_index] + s[first_index+1:]
    
    # Second occurrence of the character
    second_index = s.rfind(c)
    if second_index != -1:
        s = s[:second_index] + s[second_index+1:]
    
    return s
