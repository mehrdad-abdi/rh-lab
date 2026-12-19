def remove_Occ(s, c):
    while c in s:
        s = s.replace(c, '', 1)
    while c in s:
        s = s.replace(c, '', 1)
    return s
