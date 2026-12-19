def remove_Occ(s, c):
    # Remove first occurrence of character c
    index = s.find(c)
    if index != -1:
        s = s[:index] + s[index+1:]
    # Remove last occurrence of character c
    index = s.rfind(c)
    if index != -1:
        s = s[:index] + s[index+1:]
    return s

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
