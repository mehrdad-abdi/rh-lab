def remove_Occ(s, char):
    # Remove the first occurrence of the character
    s = s.replace(char, '', 1)
    # Remove the last occurrence of the character
    s = s.replace(char, '', -1)
    return s

# Test cases
assert remove_Occ("hello", "l") == "heo"
assert remove_Occ("abcda", "a") == "bcd"
assert remove_Occ("PHP", "P") == "H"
