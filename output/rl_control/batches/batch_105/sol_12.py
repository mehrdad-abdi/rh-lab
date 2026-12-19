def remove_Occ(s, c):
    # Remove first occurrence of character
    while s and s[0] == c:
        s = s[1:]
    # Remove last occurrence of character
    while s and s[-1] == c:
        s = s[:-1]
    return s

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
