def remove_Occ(s, ch):
    s = s.replace(ch, '', 1)  # Remove the first occurrence of ch
    s = s.replace(ch, '', 1)  # Remove the last occurrence of ch
    return s
