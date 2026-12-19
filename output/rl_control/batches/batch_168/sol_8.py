def remove_Occ(s, char):
    first_index = s.find(char)
    last_index = s.rfind(char)
    if first_index != -1 and last_index != -1:
        # Remove the first occurrence
        s = s[:first_index] + s[first_index + 1:]
        # Remove the last occurrence
        s = s[:last_index] + s[last_index + 1:]
    return s

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
