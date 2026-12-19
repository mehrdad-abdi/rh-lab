def remove_Occ(s, c):
    if c in s:
        index1 = s.index(c)
        index2 = s.rindex(c)
        return s[:index1] + s[index2+1:]
    return s

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
