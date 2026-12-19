def remove_Occ(s, char):
    # Remove the first occurrence
    index1 = s.find(char)
    if index1 != -1:
        s = s[:index1] + s[index1+1:]

    # Remove the last occurrence
    index2 = s.rfind(char)
    if index2 != -1:
        s = s[:index2] + s[index2+1:]

    return s

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
