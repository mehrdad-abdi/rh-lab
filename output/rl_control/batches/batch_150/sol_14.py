def remove_Occ(s, char):
    # Remove first occurrence
    if s.startswith(char):
        s = s[1:]
    # Remove last occurrence
    if s.endswith(char):
        s = s[:-1]
    return s

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
