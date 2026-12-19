def remove_Occ(s, c):
    # Remove the first occurrence of the character
    index = s.find(c)
    if index != -1:
        s = s[:index] + s[index+1:]

    # Remove the last occurrence of the character
    index = s.rfind(c)
    if index != -1:
        s = s[:index] + s[index+1:]

    return s

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
