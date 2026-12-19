def remove_Occ(s, char):
    # Remove first occurrence
    while char in s:
        s = s.replace(char, '', 1)
    # Remove last occurrence
    while char in s:
        s = s.replace(char, '', 1)
    return s
