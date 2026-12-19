def remove_Occ(s, ch):
    # Remove first occurrence of character
    while s and s[0] == ch:
        s = s[1:]
    # Remove last occurrence of character
    while s and s[-1] == ch:
        s = s[:-1]
    return s

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
