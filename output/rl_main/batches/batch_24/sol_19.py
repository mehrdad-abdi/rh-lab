def remove_Occ(s, char):
    # remove first occurrence
    s = s.replace(char, "", 1)
    # remove last occurrence
    s = s.replace(char, "", -1)
    return s
