def remove_Occ(s, c):
    s = s.replace(c, "", 1)  # Remove first occurrence of c
    s = s.replace(c, "", -1)  # Remove last occurrence of c
    return s
