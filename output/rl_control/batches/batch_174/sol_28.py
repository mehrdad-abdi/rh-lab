def remove_Occ(s, c):
    # Remove the first occurrence of c
    s = s.replace(c, "", 1)
    # Remove the last occurrence of c
    s = s.rstrip(c)
    return s
