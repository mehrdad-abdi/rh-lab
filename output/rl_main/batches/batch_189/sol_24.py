def remove_Occ(s, ch):
    s = s.replace(ch, "", 1)  # Remove first occurrence of ch
    s = s.replace(ch, "", 1)  # Remove last occurrence of ch
    return s
