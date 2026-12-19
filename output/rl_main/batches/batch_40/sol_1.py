def remove_Occ(s, c):
    s1 = s.replace(c, "")
    s2 = s1.replace(c, "", 1)
    return s2
