def remove_Occ(string, char):
    # Remove first occurrence of character
    first_occ = string.find(char)
    if first_occ != -1:
        string = string[:first_occ] + string[first_occ+1:]
    
    # Remove last occurrence of character
    last_occ = string.rfind(char)
    if last_occ != -1:
        string = string[:last_occ] + string[last_occ+1:]
    
    return string
