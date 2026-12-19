def remove_Occ(s, ch):
    s = s.replace(ch, '', 1)  # Remove the first occurrence
    s = s.replace(ch, '', 1)  # Remove the last occurrence
    return s
