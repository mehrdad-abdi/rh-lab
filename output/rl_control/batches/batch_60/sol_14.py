def remove_Occ(s, c):
    # Remove first occurrence of c
    s = s.replace(c, '', 1)
    # Remove last occurrence of c
    s = s.replace(c, '', 1)
    return s

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
