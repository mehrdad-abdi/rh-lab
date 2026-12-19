def remove_Occ(s, c):
    # Remove first occurrence
    index1 = s.find(c)
    if index1 != -1:
        s = s[:index1] + s[index1+1:]

    # Remove last occurrence
    index2 = s.rfind(c)
    if index2 != -1:
        s = s[:index2] + s[index2+1:]

    return s

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
