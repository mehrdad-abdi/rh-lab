def remove_Occ(s, char):
    s1 = s.replace(char, '', 1)  # Remove the first occurrence
    s2 = s1.replace(char, '', 1)  # Remove the second occurrence
    return s2

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
