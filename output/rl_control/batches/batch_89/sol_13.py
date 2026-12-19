def remove_Occ(s, char):
    # Remove first occurrence
    first_occurrence = s.find(char)
    if first_occurrence != -1:
        s = s[:first_occurrence] + s[first_occurrence + 1:]

    # Remove last occurrence
    last_occurrence = s.rfind(char)
    if last_occurrence != -1:
        s = s[:last_occurrence] + s[last_occurrence + 1:]

    return s

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
