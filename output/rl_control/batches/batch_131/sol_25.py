def remove_Occ(s, c):
    # Remove first occurrence
    if s.startswith(c):
        s = s[1:]
    
    # Remove last occurrence
    if s.endswith(c):
        s = s[:-1]
    
    return s

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
