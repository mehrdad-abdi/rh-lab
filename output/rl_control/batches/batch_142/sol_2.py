def remove_Occ(s, ch):
    index1 = s.find(ch)
    index2 = s.rfind(ch)
    if index1 == -1 and index2 == -1:
        return s
    if index1 == -1:
        return s[:index2] + s[index2 + 1:]
    if index2 == -1:
        return s[:index1] + s[index1 + 1:]
    return s[:index1] + s[index1 + 1:index2] + s[index2 + 1:]

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
