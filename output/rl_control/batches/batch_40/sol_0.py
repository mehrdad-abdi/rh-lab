def remove_Occ(s, char):
    # Find the first occurrence of the character
    first_occ = s.find(char)
    # Find the last occurrence of the character
    last_occ = s.rfind(char)
    
    # If the character is not found, return the original string
    if first_occ == -1 or last_occ == -1:
        return s
    
    # Remove the first occurrence
    s = s[:first_occ] + s[first_occ+1:]
    # Remove the last occurrence
    s = s[:last_occ] + s[last_occ+1:]
    
    return s
