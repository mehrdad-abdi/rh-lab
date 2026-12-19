def remove_Occ(s, c):
    if c not in s:
        return s
    count = s.count(c)
    index1 = s.find(c)
    index2 = s.rfind(c)
    if count == 1:
        return s[:index1] + s[index2 + 1:]
    else:
        return s[:index1] + s[index1 + 2:index2] + s[index2 + 3:]

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
