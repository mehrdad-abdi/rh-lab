def remove_Occ(s, char):
    s = s.replace(char, '', 1)  # Remove first occurrence
    s = s.replace(char, '', -1)  # Remove all occurrences
    return s
