def remove_Occ(s, c):
    s = s.replace(c, '', 1)  # Remove the first occurrence of c
    s = s.replace(c, '', -1)  # Remove the last occurrence of c
    return s
