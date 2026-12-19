def remove_Occ(s, c):
    # Remove the first occurrence of c
    s = s.replace(c, "", 1)
    # Remove the last occurrence of c
    s = s.rreplace(c, "", 1)
    return s

# Test cases
assert remove_Occ("hello", "l") == "heo"
assert remove_Occ("abcda", "a") == "bcd"
assert remove_Occ("PHP", "P") == "H"
