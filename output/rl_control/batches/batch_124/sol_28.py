def remove_Occ(s, char):
    # Find the first occurrence of the character
    first_occ = s.find(char)
    # If the character is not found, return the original string
    if first_occ == -1:
        return s
    # Remove the first occurrence
    s = s[:first_occ] + s[first_occ + 1:]
    # Find the second occurrence of the character (if it exists)
    second_occ = s.rfind(char)
    # If the character is not found, return the modified string
    if second_occ == -1:
        return s
    # Remove the second occurrence
    s = s[:second_occ] + s[second_occ + 1:]
    return s

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
