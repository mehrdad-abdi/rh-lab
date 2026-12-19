def remove_Occ(s, char):
    while char in s:
        s = s.replace(char, "", 1)
        s = s.replace(char, "", 1)
    return s
