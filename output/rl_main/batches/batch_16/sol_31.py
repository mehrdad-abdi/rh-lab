def remove_Occ(s, ch):
    # Find the first occurrence of the character
    idx1 = s.find(ch)
    # Find the last occurrence of the character
    idx2 = s.rfind(ch)
    # Check if the character is present in the string
    if idx1 != -1 and idx2 != -1:
        # Remove the first occurrence
        s = s[:idx1] + s[idx1+1:]
        # Remove the last occurrence
        s = s[:idx2] + s[idx2+1:]
    return s
