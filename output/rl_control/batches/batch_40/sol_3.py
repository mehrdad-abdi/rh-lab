def remove_Occ(s, c):
    first_occurrence = s.find(c)
    last_occurrence = s.rfind(c)
    
    if first_occurrence == -1 and last_occurrence == -1:
        return s  # No occurrences of the character found
    
    if first_occurrence == last_occurrence:
        return s[:first_occurrence] + s[first_occurrence+1:]
    else:
        return s[:first_occurrence] + s[first_occurrence+1:last_occurrence] + s[last_occurrence+1:]
