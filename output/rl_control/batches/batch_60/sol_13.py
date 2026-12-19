def remove_Occ(s, ch):
    # Check if the character exists in the string
    if ch in s:
        # Remove the first occurrence of the character
        s = s.replace(ch, '', 1)
        # Remove the last occurrence of the character
        s = s.replace(ch, '', 1)
    return s
