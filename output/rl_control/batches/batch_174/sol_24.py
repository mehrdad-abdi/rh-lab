def remove_Occ(s, char):
    # Remove the first occurrence of char
    while char in s:
        s = s[:s.index(char)] + s[s.index(char)+1:]
    # Remove the last occurrence of char
    while char in s:
        s = s[:s.rindex(char)] + s[s.rindex(char)+1:]
    return s

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
