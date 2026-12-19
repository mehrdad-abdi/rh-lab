def remove_Occ(s, c):
    s = s.replace(c, "")
    return s[:-1] + s[-2:]
