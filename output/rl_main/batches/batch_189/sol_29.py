def remove_Occ(s, c):
    s = s.replace(c, "", 1)  # Remove first occurrence
    s = s.replace(c, "", 1)  # Remove second occurrence
    return s
