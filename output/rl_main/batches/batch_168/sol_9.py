def remove_Occ(s, c):
    s = s.replace(c, "", 1)
    s = s.replace(c, "", -1)
    return s
