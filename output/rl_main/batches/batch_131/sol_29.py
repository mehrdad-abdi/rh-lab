def remove_Occ(s, char):
    s = s.replace(char, "", 1)  # Remove the first occurrence of the character
    s = s.replace(char, "", 1)  # Remove the last occurrence of the character
    return s
