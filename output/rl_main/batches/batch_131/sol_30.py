def remove_Occ(s, char):
    s = s.replace(char, "", 1)  # Remove first occurrence of char
    s = s.replace(char, "", 1)  # Remove last occurrence of char
    return s
