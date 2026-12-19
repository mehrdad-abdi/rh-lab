def remove_Occ(s, char):
    s = s.replace(char, "", 1)  # Remove the first occurrence
    s = s.replace(char, "", 1)  # Remove the last occurrence
    return s
