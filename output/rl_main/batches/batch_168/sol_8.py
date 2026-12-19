def remove_Occ(s, char):
    s = s.replace(char, "", 1)
    s = s.replace(char, "", -1)
    return s
