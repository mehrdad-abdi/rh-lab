def remove_Occ(s, char):
    first_occurrence = s.find(char)
    last_occurrence = s.rfind(char)
    
    if first_occurrence != -1:
        s = s[:first_occurrence] + s[first_occurrence+1:]
    
    if last_occurrence != -1:
        s = s[:last_occurrence] + s[last_occurrence+1:]
    
    return s
