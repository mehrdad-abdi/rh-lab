def remove_Occ(s, c):
    s = s.replace(c, "")
    s = s.replace(c, "", 1)  # Remove the first occurrence
    return s
