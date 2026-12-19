def remove_Occ(s, c):
    s = s.replace(c, '', 1)  # Remove the first occurrence
    s = s.replace(c, '', -1)  # Remove the last occurrence
    return s
