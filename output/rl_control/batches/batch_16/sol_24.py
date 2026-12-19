def remove_Occ(s, ch):
    s = s.replace(ch, "", 1)  # Remove first occurrence
    return s.replace(ch, "", 1)  # Remove last occurrence
