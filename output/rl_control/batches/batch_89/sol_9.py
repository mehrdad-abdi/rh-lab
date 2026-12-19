def remove_Occ(s, char):
    if char not in s:
        return s
    first_occ = s.index(char)
    last_occ = s.rindex(char)
    return s[:first_occ] + s[first_occ+1:last_occ] + s[last_occ+1:]

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
