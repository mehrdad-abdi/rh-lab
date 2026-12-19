def remove_Occ(s, ch):
    # Find the first occurrence of the character
    first_index = s.find(ch)
    # Find the last occurrence of the character
    last_index = s.rfind(ch)
    # If the character does not exist in the string, return the original string
    if first_index == -1:
        return s
    # If the character exists, remove the first occurrence
    if first_index < last_index:
        s = s[:first_index] + s[first_index+1:]
    # If the character exists, remove the last occurrence
    if first_index < last_index:
        s = s[:last_index] + s[last_index+1:]
    return s

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
